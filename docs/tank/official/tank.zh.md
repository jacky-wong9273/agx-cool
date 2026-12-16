# 多人坦克大战

## 先跑通一次

四人混战，按最终名次计分。下面是一个有效的空指令起点：

```js
function act(observation) {
  return { commands: [] };
}
```

1. 下载本页示例，在自己的电脑上修改和测试。
2. 到[比赛](#/competitions)选择坦克，登录、报名并上传代码。
3. 在[我的比赛](#/my-competitions)看检查结果，再打开对局回放。

参数名可以自选；文档统一写成 `act(observation)`。观测与动作的完整结构在下文。


本文说明写参赛程序需要的接口和规则。表格中的名称、数字和字段均按当前引擎行为整理；提交者应把地图、队列和逐拍结算作为确定性状态机实现。正式比赛采用默认配置，页面显示的配额与准入检查结果以平台为准。

<a id="overview"></a>
## 1. 概述

运行时在隔离的 QuickJS 上下文调用 `act(observation)`。返回 `{commands: [...], speech: [...], loadout?: string}`；首个包可选择 `shield`、`boost`、`cloak`、`repair` 或 `pierce`，后续包省略 `loadout`。缺少方法说明不会导致拒收；如填写，应位于源码前 200 行内。

本比赛由四个独立席位组成自由混战（free-for-all）。每个席位控制一辆坦克，没有队友共享状态或合并动作。默认地图边长为 21 格，默认每席三条命，物理频率为每秒 10 拍，默认最长 1200 拍，即 120 秒。单局结束后，积分最高者取得更高名次；同分时依次比较剩余命、存活时生命、累计伤害和被淘汰时间，所有比较量仍相同则并列。积分公式为 `3 × 击杀数 + 2 × 星核数 + 2 × 剩余命`。

静止坦克位于半整数格中心，移动坦克在格中心间连续插值。首拍观察含完整地图，后续观察只在地图版本改变时再次附带地图。策略可以把观察直接喂给自己的模拟器，也可以把本人训练导出的观察与动作逐行对齐。渲染和动画不影响规则；碰撞、可见性和队列消费会影响结果，必须精确实现。

比赛每 5 分钟开一轮，已报名并上传合格代码的参赛者每轮最多打一局。上一局尚未结束时跳过当轮，不补赛；已分配的对局保留开局冻结的代码。其他细则见[通用规则页](#/docs/common)。
为保证每轮分组整除，主办方可能派参赛者补位，成绩照常计算，具体是哪些账号不公开。

<a id="match-flow"></a>
## 2. 一局的流程

创建 `Arena(seed, config)` 时先校验配置、生成四重旋转对称地图、清理出生区和星核区，然后建立四辆坦克。种子同时决定地图随机数和补给随机数；相同种子与配置得到相同地图和初始状态。首个录像帧在第 0 拍生成，而首个策略决策在推进到第 1 拍时取得 `first=true` 的观察。

![一局时序 / Match timeline](/docs/img/tank-timeline.svg)

每拍的顺序如下：

1. 把本拍需要决策的席位的观察冻结。只有坦克存活、队列为空、且距上次调用至少 `DECISION_GAP` 拍的席位会调用 `act(o)`。调用参数是该席位独享的观察快照。
2. 按冻结观察逐席调用并解析每个返回包。包结构不合法时记录故障并清空本次队列；策略异常、超时或累计预算耗尽则由运行时锁定该席，后续不再执行策略。首个包解析失败仍会分配默认护盾装备。合法队列写入该席位，语音事件按场次上限截断。
3. 从队列头扫描。炮组命令和车身命令分别有一条使用额度；队头炮组命令在炮组槽已用时等待，队头车身命令在车身槽已用或正在移动时等待；受阻队头阻止后续命令，移动不阻止队头炮组命令。`turn` 在疾驰效果的首次转向中不占用车身动作额度。
4. 到期席位的观察在队列扫描前冻结；动作效果随后按规定顺序作用于逐步更新的状态。先处理所有 `skill`，再按席位顺序处理 `aim`、`fire`、`bomb`，然后处理车身转向，按 `(seat - tick) % 4` 尝试启动 `go`。
5. 已启动的移动推进一拍。开始时设 `progress=0`，每拍先加一；连续位置为 `start + (target-start) × progress/total`，普通 `total=3`、疾驰 `total=2`，达到 `total` 才落在目的格。观察里的 `me.cell` 在移动期间直接报告目的格；引擎内部的视线和炮弹生成使用 `near_cell`，进度达到一半时切换为目的格。
6. 炮弹分两个半拍推进，依次检查坦克命中、炮弹相撞、地形阻挡或反弹；随后引爆到期炸弹。所有命中先收集，再统一扣血，因此同拍互相击毁都成立。
7. 统一应用伤害：先把同拍命中相加，出生保护存在时吸收全部伤害，否则护盾吸收其剩余部分，再扣生命并处理击杀/死亡。随后收集补给、处理复活和刷新，最后递减冷却、效果和装填计时。
8. 地形若被破坏就递增地图版本，最后重算所有席位的视野。下一次对该席位的观察会带新的 `map`。

至多剩一席未淘汰时提前结束，否则到达 `max_ticks` 结束。正式流式执行按 profile 限制调用与字节并拒绝不完整轨迹；非流式本地记录器另外在每拍前检查较小的压缩与输出保留预算，可提前以 `decision_budget` 停止，不能当作完整对局。

<a id="rules"></a>
## 3. 规则详解

### 队列与驾驶

`go` 以当前车身朝向尝试前进一格。扫描从队头进行：合法且当前可处理的命令会从队列移除；命令先分配执行槽，再尝试效果；被拒绝时也会移除并写入 `rejected`，且仍消耗所属执行槽；队头为炮组命令时仅炮组槽已用会阻止扫描；队头为车身命令时，车身槽已用或正在移动会阻止扫描。受阻队头及其后续命令保留到下一拍；正在移动或车身槽已用不阻止队头炮组命令。目标越界、地形非 `.`/`g`、或目标落在任一其他坦克的当前位置/目的格时，分别拒绝为 `out_of_bounds`、`blocked_terrain`、`blocked_tank`。`turn` 旋转 90 度；疾驰状态下本拍扫描到的第一个 `turn` 不占车身槽。`wait` 消耗车身槽但不移动。

### 炮塔、炮弹和碰撞

八个炮塔方向按 `0..7` 编号，顺序为北、东北、东、东南、南、西南、西、西北。`aim` 立即改变炮塔方向。`fire` 消耗一发弹药并设置五拍开火冷却；弹药少于最大值时按 `RELOAD_TICKS` 拍逐发装填。炮弹从发射坦克的内部 `near_cell` 格中心生成；每个半拍在内部双倍坐标上加一次 `TURRET[dir]`，即世界坐标每个非零轴移动半格。每半拍依次检查坦克命中（严格小于 `HITBOX`）、同点炮弹相撞、交换位置相撞，再检查地形。普通炮弹命中造成 1 点；穿甲效果只强化下一发为 2 点，并在第一次可破坏地形接触后消耗穿透（对角碰撞可能同时涉及两格）。炮弹在未反弹前不能伤害自己的坦克；反弹后可伤害原主。钢板 `s` 阻挡直射；斜射遇单轴阻挡反射对应轴，双轴均阻挡时两轴反射，最多 `MAX_BOUNCES` 次。

砖墙 `b` 的耐久为 `BRICK_HP`，普通炮弹每次造成一点地形伤害；土堆 `m` 一次命中即可破坏。穿甲弹对可破坏地形使用足够大的伤害值并继续前进。水面 `w` 不可供坦克行驶，但不属于炮弹实体阻挡集合。

### 炸弹与技能

`bomb` 在坦克起点格放置一枚炸弹，移动中也如此，不是 `me.cell` 的目的格。引信每拍减一，到零时以放置格为中心向四个轴向扩散，最多 `BOMB_RANGE` 格；遇到钢板停止，遇到砖墙或土堆计入地形伤害并停止。爆炸造成 `BOMB_DAMAGE` 点伤害；同一席同时只能有一枚，爆炸后进入 `BOMB_COOLDOWN` 拍冷却。

首拍可选择的 `loadout` 是 `SKILLS` 的键之一：`shield`、`boost`、`cloak`、`repair`、`pierce`。未知或缺失值实际按护盾技能使用，但 `loadout` 事件中的 `accepted` 字段会标记为否。技能命令首先检查技能存在和 `skill_cd`；冷却中产生 `skill_cooldown` 拒绝事件。护盾持续 30 拍并吸收 `SHIELD_POINTS` 点；疾驰持续 40 拍并把移动改为两拍；隐身持续 40 拍，开火会立即移除隐身；维修立即回复一点生命但不超过 `MAX_HP`；穿甲持续 60 拍并只强化下一发。五种技能的释放冷却分别为 120、100、140、150、110 拍。

### 可见性、星核和补给

距离平方超过 `VISION²` 或保守 supercover 视线穿过 `OPAQUE` 地形时不可见。草丛 `g` 中的远处坦克隐藏，开火后 `REVEAL_AFTER_FIRE` 拍内会暴露；隐身坦克在相邻一格内仍需通过视线检查才能可见。观察只包含当前可见对手、可见炮弹和可见炸弹，自己的对象免可见性过滤，但炮弹仍受列表长度上限约束。

在 tick 为 `STAR_INTERVAL` 的倍数时检查星核，候选点是中心和距中心 `STAR_RING` 的四个轴向点；只有场上没有星核且候选点同时未被坦克、炸弹或补给占用并且可通行时，才用补给随机流从候选中选一个。tick 对 `CRATE_INTERVAL` 取余等于 `CRATE_INTERVAL/2` 时（默认 75、225、375…）尝试生成一个四重旋转轨道；75 拍组为 `ammo`，225 拍组为 `repair`，轮换按 `tick // CRATE_INTERVAL` 的奇偶确定。四格必须都是地面、未被占用且不在出生点，非星核补给总数加四不得超过 `MAX_CRATES`。弹药补给恢复满弹，维修补给回复一点生命。

### 生命、出生保护与名次

坦克初始生命为 `MAX_HP`。同拍命中先汇总；有出生保护时全部伤害被吸收，只有没有出生保护时护盾才吸收汇总伤害。生命降至零时记录所有攻击者的伤害、扣除一条命并清空队列、效果和移动；仍有命则等待 `RESPAWN_TICKS` 拍，以出生点为 BFS 起点按排序 frontier 找最近可通行且未占用格，找不到就继续等待，复活后获得 `SPAWN_GUARD_TICKS` 拍保护。无剩余命时记录淘汰拍。每名获得伤害归属的非自身攻击者都会增加一次击杀计数；事件中的 `killer` 仅是伤害最多者，平手取较小席位；自毁或无攻击者不增加击杀。排名键完全相同的席位并列；淘汰拍越晚者在该字段更优。

<a id="constants"></a>
## 4. 常数表
以下数值常数直接从规则模块生成。测试重新运行 `export_tank_tables.py`，逐字节比较生成标记之间的表格，不手工维护这些数字。

<!-- generated:tank-constants begin -->
|名称|数值|单位或含义|
|---|---:|---|
|`PARTICIPANT_COUNT`|4|席位数|
|`TEAM_IDS`|0,1,2,3|独立队伍标识|
|`TICK_HZ`|10|拍/秒|
|`MAX_HP`|3|最大生命点|
|`MAX_AMMO`|4|最大弹药发数|
|`RELOAD_TICKS`|12|逐发装填拍数|
|`FIRE_COOLDOWN`|5|开火冷却拍数|
|`MOVE_TICKS`|3|普通移动拍数|
|`BOOST_MOVE_TICKS`|2|疾驰移动拍数|
|`RESPAWN_TICKS`|30|复活等待拍数|
|`SPAWN_GUARD_TICKS`|20|出生保护拍数|
|`BOMB_FUSE`|20|炸弹引信拍数|
|`BOMB_COOLDOWN`|40|炸弹爆炸后冷却拍数|
|`BOMB_DAMAGE`|2|爆炸伤害点数|
|`BOMB_RANGE`|2|十字扩散格数|
|`VISION`|8|视野半径格数|
|`REVEAL_AFTER_FIRE`|5|开火后暴露拍数|
|`DECISION_GAP`|2|决策最小间隔拍数|
|`STAR_INTERVAL`|50|星核检查间隔拍数|
|`STAR_RING`|3|星核轴向距离格数|
|`CRATE_INTERVAL`|150|补给周期拍数|
|`MAX_CRATES`|8|场上非星核补给上限|
|`MAX_BOUNCES`|2|炮弹最大反弹次数|
|`HITBOX`|0.45|命中判定半径|
|`BRICK_HP`|2|砖墙耐久点|
|`MAX_COMMANDS`|16|单次返回命令上限|
|`SPEECH_CHARS`|40|单条语音字符上限|
|`SPEECH_LIMIT`|32|每席语音事件上限|
|`OBS_SHELLS`|12|观察最多炮弹数|
|`OBS_EVENTS`|12|观察保留事件数|
|`SHIELD_POINTS`|2|护盾吸收点数|
|`PACKED_CHECK`|10|压缩预算检查间隔拍数|
|`PACKED_RESERVE_RATIO`|3|压缩保留比例|
|`FRAME_RESERVE`|24576|帧保留预算字节|
|`MAX_CALLS`|4096|单局决策轨迹调用上限|
|`MAX_PACKED_BYTES`|262144|决策轨迹压缩字节上限|
|`MAX_RAW_BYTES`|8388608|决策轨迹原始字节上限|
|`OUTPUT_BUDGET`|1998848|录像输出预算字节|
|`ROW_MAX`|6144|单行轨迹上限字节|
|`SEATS`|4|席位别名|
|`STATIC_RESERVE`|24576|静态元数据保留预算字节|
<!-- generated:tank-constants end -->

非流式本地记录器使用 `MAX_CALLS`、`MAX_RAW_BYTES`、`MAX_PACKED_BYTES` 和压缩输出保留量；正式流式执行改用流式轨迹及下表 profile 调用与字节上限。这是两条不同记录路径，不是嵌套上限。

<!-- generated:tank-skills begin -->
|技能|冷却拍|持续拍|模板|
|---|---|---|---|
|shield|120|30|bastion|
|boost|100|40|warden|
|cloak|140|40|warden|
|repair|150|0|bastion|
|pierce|110|60|lancer|
<!-- generated:tank-skills end -->

<!-- generated:tank-config begin -->
|配置|默认值|允许范围|
|---|---|---|
|map_size|21|17–25（奇数）|
|max_ticks|1200|300–1200|
|lives|3|1–5|
<!-- generated:tank-config end -->

<!-- generated:tank-directions begin -->
|系统|编号|向量|
|---|---|---|
|车身|0|0,-1|
|车身|1|1,0|
|车身|2|0,1|
|车身|3|-1,0|
|炮塔|0|0,-1|
|炮塔|1|1,-1|
|炮塔|2|1,0|
|炮塔|3|1,1|
|炮塔|4|0,1|
|炮塔|5|-1,1|
|炮塔|6|-1,0|
|炮塔|7|-1,-1|
<!-- generated:tank-directions end -->

<!-- generated:tank-terrain begin -->
|字符|含义|
|---|---|
|.|可行驶地面|
|s|不透明钢板；炮弹实体阻挡|
|b|不透明砖墙；炮弹实体阻挡|
|m|不透明土堆；炮弹实体阻挡|
|g|可行驶草丛|
|w|阻挡坦克的水面|
|PASSABLE|.,g|
|OPAQUE|b,m,s|
|SOLID_FOR_SHELLS|b,m,s|
<!-- generated:tank-terrain end -->

方向表：车身 `HULL[0..3]` 为北、东、南、西；炮塔 `TURRET[0..7]` 为北、东北、东、东南、南、西南、西、西北。地形字符为 `.` 地面、`s` 钢板、`b` 砖墙、`m` 土堆、`g` 草丛、`w` 水面。默认配置为 `map_size=21`、`max_ticks=1200`、`lives=3`；校验范围分别为 17–25 的奇数、300–1200、1–5。

<a id="map"></a>
## 5. 场地与地图

![默认地图，种子 17 / Default generated map, seed 17](/docs/img/tank-map.svg)

地图数组按 `map[y][x]` 编址，左上是 `(0,0)`，x 向右、y 向下；格中心世界坐标为 `(x+0.5,y+0.5)`。外圈固定为 `s`。地图生成器用独立随机流 `tank-v3-map:<seed>:<size>`，最多尝试 64 次；每个四重旋转轨道只取一次随机数，区间依次映射为 `s<.06`、`b<.21`、`m<.28`、`g<.41`、`w<.45`、否则 `.`。顺时针旋转公式为 `(x,y) → (n-1-y,x)`；出生点是 `(2,2)` 及其三次旋转。每个出生点邻域和中心三乘三、五个星核点清空，并要求出生点和星核点从出生点可通行连通；64 次仍失败就抛出地图生成错误。补给使用另一个 `tank-v3:<seed>` 随机流。

地形含义如下：`.` 是可行驶地面，`g` 是可行驶草丛，`s` 是不可破坏钢板，`b` 是有耐久的砖墙，`m` 是一击可破坏土堆，`w` 是阻挡坦克而不阻挡炮弹的水面。`s/b/m` 同时遮挡视线和普通炮弹；钢板可使斜射改变方向。地图首拍下发为字符串数组；每次地形改变后用新数组替换缓存。模拟器应保留初始地图与当前地图两个版本，以便重放地形事件。

<a id="observation"></a>
## 6. 观察格式

顶层字段路径必须按以下含义实现。数组的 `[]` 表示数组元素；本节样例来自固定种子 17 的本地引擎首个决策，完整保留了地图行。

|字段路径|类型|含义|
|---|---|---|
|`tick`|整数|当前拍|
|`first`|布尔|是否该席首次决策|
|`size`|整数|地图边长|
|`center`|数值数组|中心格世界坐标 `[x,y]`|
|`center[]`|数值|中心坐标分量|
|`me`|对象|本席完整状态|
|`me.seat`|整数|席位标识|
|`me.x`|数值|连续世界坐标|
|`me.y`|数值|连续世界坐标|
|`me.cell`|整数数组|静止时当前位置；移动时目的格坐标|
|`me.cell[]`|整数|目的格坐标分量；视线计算另用内部最近格|
|`me.moving`|布尔|是否正在移动|
|`me.hull`|整数|车身和炮塔方向 0–3 / 0–7|
|`me.turret`|整数|车身和炮塔方向 0–3 / 0–7|
|`me.hp`|整数|生命、弹药、装填计时|
|`me.ammo`|整数|生命、弹药、装填计时|
|`me.reload`|整数|生命、弹药、装填计时|
|`me.fireCd`|整数|对应冷却计时|
|`me.skillCd`|整数|对应冷却计时|
|`me.bombCd`|整数|对应冷却计时|
|`me.skill`|字符串或空值|首拍选择的技能|
|`me.effects`|对象|有效果名到剩余拍数的映射|
|`me.shieldHp`|整数|护盾剩余吸收量、穿甲待发标志|
|`me.pierce`|布尔|护盾剩余吸收量、穿甲待发标志|
|`me.bombActive`|布尔|本席是否已有炸弹|
|`me.lives`|整数|生命、积分、击杀、死亡、星核|
|`me.score`|整数|生命、积分、击杀、死亡、星核|
|`me.kills`|整数|生命、积分、击杀、死亡、星核|
|`me.deaths`|整数|生命、积分、击杀、死亡、星核|
|`me.stars`|整数|生命、积分、击杀、死亡、星核|
|`rivals`|对象数组|当前可见对手|
|`rivals[]`|对象|可见对象；每项含 `seat,x,y,cell,moving,hull,turret,hp,effects`；只暴露 shield/boost/spawn_guard 效果|
|`rivals[].seat`|整数/数值|对手席位及连续坐标|
|`rivals[].x`|整数/数值|对手席位及连续坐标|
|`rivals[].y`|整数/数值|对手席位及连续坐标|
|`rivals[].cell`|整数数组|最近格与移动状态|
|`rivals[].moving`|布尔|最近格与移动状态|
|`rivals[].hull`|整数|车身、炮塔、生命|
|`rivals[].turret`|整数|车身、炮塔、生命|
|`rivals[].hp`|整数|车身、炮塔、生命|
|`rivals[].effects`|对象|仅公开 shield/boost/spawn_guard 剩余拍|
|`board`|数组|所有席位的 `[seat,score,lives,alive]`|
|`board[]`|数组|单席排名状态行|
|`board[][]`|整数|固定四元组 `[seat,score,lives,alive]`，`alive` 为 0/1|
|`shells`|数组|可见炮弹 `[x,y,dir,owner]`|
|`shells[]`|数组|一枚炮弹的 `[x,y,dir,owner]`|
|`pickups`|数组|补给 `[kind,x,y]`|
|`pickups[]`|数组|一件补给的 `[kind,x,y]`|
|`bombs`|数组|可见炸弹 `[x,y,fuse,owner]`|
|`bombs[]`|数组|一枚炸弹的 `[x,y,fuse,owner]`|
|`events`|数组|该席最近事件消息|
|`map`|字符串数组|地图版本改变时出现|
|`map[]`|字符串|一行地形字符|

观察不泄露不可见对手的生命、炮塔或位置；`rivals` 按 seat 顺序而非距离排序。距离判断以观察者 `near_cell` 为基准，要求距离平方不超过 `VISION²` 且 supercover 路径不穿过 `s/b/m`；Chebyshev 相邻一格可免草丛或隐身遮蔽，但仍需通过视线检查，远处草丛目标在最近开火后 `REVEAL_AFTER_FIRE` 拍内可见。自己的状态与炸弹可见，自己的炮弹免视线过滤但仍受炮弹列表长度上限约束；炮弹按其所在格和视线筛选，他人的草丛炸弹始终隐藏，非草丛炸弹还须通过格子视线检查。事件是席位收件箱的最近 `OBS_EVENTS` 项，命中、击杀、拒绝、补给和复活消息进入收件箱；地形变化通过下一份地图快照传递，不在收件箱中下发。以下 JSON 是真实输出，未对对象字段做删减；空数组表示该拍确实没有对应实体。

除 `map` 仅在首次或地形变化后下发外，表中字段每次决策都下发。坐标单位为格：原点在左上，x 向右、y 向下；整数格坐标在 `0..size-1`，静止坦克和补给位于格中心，移动坦克在格中心间连续插值。`size` 是 `17..25` 的奇数，`tick` 在 `1..max_ticks`，`center` 是 `[size/2,size/2]`，席位和物主编号在 `0..3`。`board` 固定四行，存活标记为 `0|1`。没有队友。

生命为 `0..MAX_HP`，弹药为 `0..MAX_AMMO`，剩余命为 `0..配置命数`，击杀、死亡、星核与积分均为非负整数。车身和炮塔方向分别为 `0..3`、`0..7`。装填、开火、技能和炸弹计时器表示非负剩余拍数，上界见对应常数。`skill` 在首拍选择前为 null，之后为五种技能键之一。`effects` 将有效的 shield/boost/cloak/pierce/spawn_guard 映射为正的剩余拍数，对手仅暴露 shield/boost/spawn_guard。护盾点数在 `0..SHIELD_POINTS`，pierce、moving、bombActive 是布尔值。

`rivals` 最多三个可见席位；`shells` 最多 `OBS_SHELLS` 行，按距离平方、炮弹 ID 排序，位置单位为半格。`pickups` 全局可见，最多 `MAX_CRATES` 个非星核补给和一个星核，种类为 `star|ammo|repair`。每名物主最多一枚炸弹，观察时引信为正。自己的炮弹也受炮弹列表长度上限约束。

`events` 最多保留 `OBS_EVENTS` 个席位消息元组：`["rejected", command, reason]`、`["hit_dealt", target, damage]`、`["hit_taken", shooter, damage]`、`["kill", victim]`、`["died", killer]`（无归属时 killer 为 `-1`）、`["pickup", kind]`、`["respawn", x, y]`。它不是回放的全局事件流。观察不含 `map_version` 字段，出现 `map` 时替换缓存。拒绝原因见动作节。

```json
{
  "board": [
    [
      0,
      6,
      3,
      1
    ],
    [
      1,
      6,
      3,
      1
    ],
    [
      2,
      6,
      3,
      1
    ],
    [
      3,
      6,
      3,
      1
    ]
  ],
  "bombs": [],
  "center": [
    10.5,
    10.5
  ],
  "events": [],
  "first": true,
  "map": [
    "sssssssssssssssssssss",
    "s...bm....bb....g...s",
    "s...w..gb.b.g..b....s",
    "s.....g...g..m..g...s",
    "sg.g....mw..sbm...wbs",
    "s.b..gbg..gm.wwg...ms",
    "s...mw..sm..gg.b.g..s",
    "s..mbwg..s..g..g..g.s",
    "s.g.s.gg..b...s.m.b.s",
    "sb...m.......sm.w...s",
    "sbbg.g..b...b..g.gbbs",
    "s...w.ms.......m...bs",
    "s.b.m.s...b..gg.s.g.s",
    "s.g..g..g..s..gwbm..s",
    "s..g.b.gg..ms..wm...s",
    "sm...gww.mg..gbg..b.s",
    "sbw...mbs..wm....g.gs",
    "s...g..m..g...g.....s",
    "s....b..g.b.bg..w...s",
    "s...g....bb....mb...s",
    "sssssssssssssssssssss"
  ],
  "me": {
    "ammo": 4,
    "bombActive": false,
    "bombCd": 0,
    "cell": [
      18,
      2
    ],
    "deaths": 0,
    "effects": {},
    "fireCd": 0,
    "hp": 3,
    "hull": 2,
    "kills": 0,
    "lives": 3,
    "moving": false,
    "pierce": false,
    "reload": 0,
    "score": 6,
    "seat": 0,
    "shieldHp": 0,
    "skill": null,
    "skillCd": 0,
    "stars": 0,
    "turret": 5,
    "x": 18.5,
    "y": 2.5
  },
  "pickups": [],
  "rivals": [],
  "shells": [],
  "size": 21,
  "tick": 1
}
```


<a id="observation-schema"></a>
### 观测数据结构

<!-- tank-observation-schema begin -->
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "/docs/schema/tank.observation.schema.json",
  "title": "Tank observation",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "tick",
    "first",
    "size",
    "center",
    "me",
    "rivals",
    "board",
    "shells",
    "pickups",
    "bombs",
    "events"
  ],
  "properties": {
    "tick": {
      "type": "integer",
      "minimum": 0
    },
    "first": {
      "type": "boolean"
    },
    "size": {
      "type": "integer",
      "minimum": 17,
      "maximum": 25
    },
    "center": {
      "$ref": "#/$defs/worldPoint"
    },
    "me": {
      "$ref": "#/$defs/tank"
    },
    "rivals": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/rival"
      },
      "maxItems": 3
    },
    "board": {
      "type": "array",
      "minItems": 4,
      "maxItems": 4,
      "items": {
        "$ref": "#/$defs/boardRow"
      }
    },
    "shells": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/shell"
      },
      "maxItems": 12
    },
    "pickups": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/pickup"
      }
    },
    "bombs": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/bomb"
      }
    },
    "map": {
      "type": "array",
      "minItems": 17,
      "maxItems": 25,
      "items": {
        "type": "string",
        "pattern": "^[.sbmgw]{17,25}$"
      }
    },
    "events": {
      "type": "array",
      "maxItems": 12,
      "items": {
        "type": "array",
        "minItems": 1,
        "maxItems": 3,
        "items": {
          "type": [
            "string",
            "integer"
          ]
        }
      }
    }
  },
  "$defs": {
    "worldPoint": {
      "type": "array",
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        }
      ],
      "items": false,
      "minItems": 2,
      "maxItems": 2
    },
    "cell": {
      "type": "array",
      "prefixItems": [
        {
          "type": "integer",
          "minimum": 0
        },
        {
          "type": "integer",
          "minimum": 0
        }
      ],
      "items": false,
      "minItems": 2,
      "maxItems": 2
    },
    "effects": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "shield": {
          "type": "integer",
          "minimum": 1
        },
        "boost": {
          "type": "integer",
          "minimum": 1
        },
        "cloak": {
          "type": "integer",
          "minimum": 1
        },
        "pierce": {
          "type": "integer",
          "minimum": 1
        },
        "spawn_guard": {
          "type": "integer",
          "minimum": 1
        }
      }
    },
    "tank": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "seat",
        "x",
        "y",
        "cell",
        "moving",
        "hull",
        "turret",
        "hp",
        "ammo",
        "fireCd",
        "reload",
        "skill",
        "skillCd",
        "effects",
        "shieldHp",
        "pierce",
        "bombCd",
        "bombActive",
        "lives",
        "score",
        "kills",
        "deaths",
        "stars"
      ],
      "properties": {
        "seat": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "x": {
          "type": "number"
        },
        "y": {
          "type": "number"
        },
        "cell": {
          "$ref": "#/$defs/cell"
        },
        "moving": {
          "type": "boolean"
        },
        "hull": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "turret": {
          "type": "integer",
          "minimum": 0,
          "maximum": 7
        },
        "hp": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "ammo": {
          "type": "integer",
          "minimum": 0,
          "maximum": 4
        },
        "fireCd": {
          "type": "integer",
          "minimum": 0
        },
        "reload": {
          "type": "integer",
          "minimum": 0
        },
        "skill": {
          "type": [
            "string",
            "null"
          ]
        },
        "skillCd": {
          "type": "integer",
          "minimum": 0
        },
        "effects": {
          "$ref": "#/$defs/effects"
        },
        "shieldHp": {
          "type": "integer",
          "minimum": 0,
          "maximum": 2
        },
        "pierce": {
          "type": "boolean"
        },
        "bombCd": {
          "type": "integer",
          "minimum": 0
        },
        "bombActive": {
          "type": "boolean"
        },
        "lives": {
          "type": "integer",
          "minimum": 0,
          "maximum": 5
        },
        "score": {
          "type": "integer",
          "minimum": 0
        },
        "kills": {
          "type": "integer",
          "minimum": 0
        },
        "deaths": {
          "type": "integer",
          "minimum": 0
        },
        "stars": {
          "type": "integer",
          "minimum": 0
        }
      }
    },
    "rival": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "seat",
        "x",
        "y",
        "cell",
        "moving",
        "hull",
        "turret",
        "hp",
        "effects"
      ],
      "properties": {
        "seat": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "x": {
          "type": "number"
        },
        "y": {
          "type": "number"
        },
        "cell": {
          "$ref": "#/$defs/cell"
        },
        "moving": {
          "type": "boolean"
        },
        "hull": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "turret": {
          "type": "integer",
          "minimum": 0,
          "maximum": 7
        },
        "hp": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "effects": {
          "$ref": "#/$defs/effects"
        }
      }
    },
    "boardRow": {
      "type": "array",
      "prefixItems": [
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        {
          "type": "integer",
          "minimum": 0
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 5
        },
        {
          "type": "integer",
          "enum": [
            0,
            1
          ]
        }
      ],
      "items": false,
      "minItems": 4,
      "maxItems": 4
    },
    "shell": {
      "type": "array",
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 7
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        }
      ],
      "items": false,
      "minItems": 4,
      "maxItems": 4
    },
    "pickup": {
      "type": "array",
      "prefixItems": [
        {
          "type": "string",
          "enum": [
            "star",
            "ammo",
            "repair"
          ]
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        }
      ],
      "items": false,
      "minItems": 3,
      "maxItems": 3
    },
    "bomb": {
      "type": "array",
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 20
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        }
      ],
      "items": false,
      "minItems": 4,
      "maxItems": 4
    }
  }
}
```
<!-- tank-observation-schema end -->
<a id="action"></a>
## 7. 动作格式

下方 schema 代码块先接受包结构，再由引擎归一化并校验。`loadout` 在 schema 层可为字符串或 null；引擎把字符串截断到 16 字符，未知值选择护盾，首拍后仍拒绝该键。speech 去除首尾空白并截断到 40 字符，不因长度拒收。

返回对象只能含 `commands`、`speech` 和首拍可选的 `loadout`。`commands` 必须是数组，长度不得超过 `MAX_COMMANDS`。动作类型完整集合为：`go`、`wait`、`fire`、`skill`、`bomb`（只含 `type`）；`turn`（还必须有 `side: left|right`）；`aim`（还必须有整数 `dir: 0..7`）。`speech` 必须是最多一项的字符串数组，每项先去空格再截断到 `SPEECH_CHARS`，每席累计最多 `SPEECH_LIMIT` 个语音事件。

`loadout` 只允许首个返回包，字符串截断到 16 个字符；引擎接受 `SKILLS` 的五个名称，未知值或缺失值实际选择 `shield`。非法对象、多余键、未知命令、错误的 `side`/`dir`、非数组 `commands`、过长队列或错误语音类型都会使整个返回包成为故障，记录 `fault`，该拍使用空队列；本地解析故障只清空本拍队列；流式运行时中策略抛异常或超出决策预算会被标记为不可用，后续调用继续返回故障。示例非法动作是 `dir:8` (`{"type":"aim","dir":8}`)：`parse_packet` 抛出 `Invalid aim`，席位故障计数加一。合法但当前不可执行的 `fire`、`go`、`skill` 或 `bomb` 只拒绝该条并保留后续队列，事件原因来自 `REJECT_REASONS`。

字段 `commands[]` 是单条命令，`speech` 是字符串数组，首拍才允许 `loadout`。动作样例：`{"commands":[{"type":"aim","dir":2},{"type":"fire"}],"speech":[],"loadout":"shield"}`。在非首拍省略 `loadout`；不应把 `onIdle` kit 的参数形状误当成服务器入口。

`commands` 与 `speech` 可省略，默认空数组。首拍的 `loadout` 可缺失或为 null；未知值或截断后不匹配的字符串选择护盾。Schema 校验包结构，引擎另外拒绝首拍之后出现的任何 `loadout` 键。喊话去除两端空白并截断到 40 字符，不因长度拒收；解析失败也丢弃喊话和请求的装备。

完整的游戏内拒绝原因是 `no_ammo`、`fire_cooldown`、`skill_cooldown`、`bomb_active`、`bomb_cooldown`、`blocked_terrain`、`blocked_tank`、`out_of_bounds`。这些是当前状态无法产生效果的合法包，与 `Invalid aim` 等解析错误不同。

JSON Schema 将数学整数视为 integer，但运行时要求 `aim.dir` 使用整数 JSON 表示（如 `2`，不能是 `2.0`）。JavaScript 输出整数，并保留首拍状态检查。


<a id="action-schema"></a>
### 动作数据结构

<!-- tank-action-schema begin -->
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "/docs/schema/tank.action.schema.json",
  "title": "Tank action packet",
  "type": "object",
  "additionalProperties": false,
  "required": [],
  "properties": {
    "commands": {
      "type": "array",
      "maxItems": 16,
      "items": {
        "oneOf": [
          {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "enum": [
                  "go",
                  "wait",
                  "fire",
                  "skill",
                  "bomb"
                ]
              }
            }
          },
          {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "type",
              "side"
            ],
            "properties": {
              "type": {
                "const": "turn"
              },
              "side": {
                "enum": [
                  "left",
                  "right"
                ]
              }
            }
          },
          {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "type",
              "dir"
            ],
            "properties": {
              "type": {
                "const": "aim"
              },
              "dir": {
                "type": "integer",
                "minimum": 0,
                "maximum": 7
              }
            }
          }
        ]
      }
    },
    "speech": {
      "type": "array",
      "maxItems": 1,
      "items": {
        "type": "string",
        "description": "Trimmed and truncated to 40 characters by the engine."
      }
    },
    "loadout": {
      "type": [
        "string",
        "null"
      ],
      "description": "First packet only; strings truncate to 16 characters. Missing, null or unknown choices select shield."
    }
  },
  "description": "Packet shape accepted by parse_packet. Presence of loadout after the first call is rejected by the stateful engine."
}
```
<!-- tank-action-schema end -->
<a id="runtime"></a>
## 8. 运行环境

服务器入口固定为 `act(o)`，返回普通 JavaScript 对象。闭包状态只在本席回调间保留；没有网络、文件、计时器、宿主时钟或 console 协议。QuickJS 提供标准 ECMAScript 语法；不能假定网络、文件、计时器或宿主专有 API。全局变量和闭包状态在同一席的连续回调之间保留，因此应避免把上一席数据写入共享可变对象。运行时为每席提供独立的带种子 `Math.random` 流，可复现且与地图、补给流分开；同一席的调用共享本席状态，不可使用真实时钟作随机源。

`tank_v3_kit.js` 是可选的参与者侧驾驶辅助。kit 接收 `onIdle(me, rivals, game)`，让 `me.go()` 等辅助方法追加命令到本次返回队列；`onIdle` 的返回值被忽略，再由 kit 生成原始 `act(o)`；它不改变服务端协议，也不绕过 `parse_packet`。直接提交原始 `act(o)` 时，观察仍是本节完整对象。控制台输出不应作为通信通道，调试请使用训练导出和回放事件。

<a id="limits"></a>
## 9. 时间与资源上限
来源：`rsi/runtime/stream_profiles.py` 的坦克 profile 与策略上限，注册入口为 `rsi/games/__init__.py`。资源数字由已登记的流式执行 profile 生成；字节值同时给出便于复刻。资源耗尽是运行时停止，不会被动作拒绝语义替代。

<!-- generated:tank-budget begin -->
|预算项|数值|单位或含义|
|---|---:|---|
|初始化 CPU|2.0|秒|
|单次 act CPU|0.2|秒|
|QuickJS 堆|134217728|字节（128 MiB）|
|QuickJS 栈|1048576|字节（1 MiB）|
|策略源码|4194304|UTF-8 字节（4 MiB）|
|观察输入|1048576|字节|
|动作输出|65536|字节|
|每席累计 CPU|10|秒|
|整局软 CPU|100|秒|
|整局硬 CPU|101|秒|
|整局 wall|160|秒|
|最大调用数|4800|次（全局 profile）|
|单行决策|1048576|字节|
|公开静态数据|1048576|字节原始上限|
|公开帧流|67108864|字节原始上限|
|公开事件流|33554432|字节原始上限|
|私有决策流|67108864|字节原始上限|
|进程地址空间|1879048192|字节（Linux）|
|最大打开文件|32|个|
|请求记录|67108864|字节|
|单条记录|1572864|字节|
|传输包|1073741824|字节|
|读取块|65536|字节|
|原始分块|1048576|字节|
|JSON 最大深度|32|层|
|容器数量上限|20000|个|
|发布校验 wall|120|秒|
<!-- generated:tank-budget end -->

决策频率由 `DECISION_GAP=2` 控制：每拍先将 tick 加一，再在队列扫描前冻结所有到期席位的观察；队列为空且距离上次调用至少两拍才再次调用。每席初始化一个独立 QuickJS 上下文，后续 `act` 复用该上下文，全局和闭包状态在本席调用间保留；整局 CPU、wall、调用数和轨迹字节预算由 profile 与记录器共同守卫。 共享机器负载下的 CPU 计时可能比空闲时高约 1.5 倍，策略应留足余量。

### 超时、出错与预算用尽

坦克每席整局累计 CPU 为 10 秒（含初始化），单次 `act` 回调上限为 200 ms；累计预算用尽或回调超时会锁定该席策略并使其离场判负、不再接收新命令，对局继续（全席离场则整局作废）。

累计预算在发起下一次调用前检查，单次回调另有独立上限；CPU 秒是策略实际计算用量，不是比赛模拟时长或墙钟等待时间。整局进程软／硬 CPU 上限为 100／101 秒，wall 上限为 160 秒；触及这些整局上限会终止执行，不把截断战场当作正常结果计分。

- **离场判负。** JS 异常、初始化或单步超时、每席预算耗尽都会使该席离场，本局不再接收新命令；已开始的移动和已发射的炮弹继续结算。
- **名次。** 引擎继续按正常比较键计算战场名次。普通完成结算与自动轮次完成结算均保留留场席的引擎名次，离场席并列最后；胜率在未离场席中选取最佳名次，最佳名次并列时平分一次胜场，其余未离场席照常计入胜率；全席离场时整局作废且不更新天梯分；每席胜率记一负。
- **指令包解析失败不算离场。** 多余字段、非法方向或过长队列只丢弃该包，命令与喊话被忽略、队列清空，下一次满足条件时仍可调用；合法但当前不可执行的命令只拒绝该条。
- **卡死与平台结果。** 看门狗终止卡死会使整局作废，仍按正常个人赛结算天梯分：卡死席排最后，其余席并列第一；胜率仅卡死席记一负，其余席不计入胜率。平台原因使整局作废，谁都不罚；作废局不重跑。

<a id="scoring"></a>
## 10. 计分与排名

名次中的累计伤害统计对其他席位的命中伤害，在出生保护或护盾吸收前累加，不等于实际扣除的生命；自伤不计入。

本局积分由击杀、星核和剩余命组成。`points()` 返回 `3 * score_kills + 2 * stars + 2 * lives`。`standings()` 依次比较积分、剩余命、存活生命、累计伤害，最后比较淘汰拍；未淘汰席位使用大于合法淘汰拍的哨兵值。比较键越大排名越高，因此淘汰越晚越优，完全相同的键共享名次。按每局名次和对手强弱更新天梯分；排行榜显示天梯分和胜率。胜率是拿到本局第一的比例：k 人并列第一时每人计 1/k；平台作废的对局不计入；正常离场时本人离场判负计为未拿第一；参赛者自身原因导致的部分席离场作废局仍结算天梯分：责任席排最后，其余席并列第一；胜率仅责任席记一负，其余席不计入胜率；全席离场作废局不更新天梯分，每席胜率记一负。按整数百分比显示，按平台统一的 half-up 规则取整数百分比；还没有计分对局时显示「—」。上一局尚未结束时跳过当轮；被跳过或作废的轮次不补赛，下一轮照常参加。本人可查看自己的历史，详见[通用规则页](#/docs/common)的计分与排名规则。

<a id="example"></a>
## 11. 示例策略

建议将四栏方法说明放在源码前 200 行：方法类别、核心思路、数据与训练、本版改动；缺少说明不会因此被拒收。下面示例是确定性的规则与状态机基线：首拍选护盾；有可见对手时按相对位置计算八方向并瞄准；弹药充足且 `fireCd == 0` 时才开火；没有目标时下一格合法就排一个 `go`，否则排 `wait`。它不预测炮弹、不搜索掩体、不管理补给，因此适合验证接口而不是代表最优策略。已用本地引擎跑过完整局；前 N 决策周期与完整局使用同一返回结构。

```js
/* METHOD
 * 方法类别: 规则与状态机
 * 核心思路: 瞄准第一个可见对手；准备好才开火；只驶向空闲可通行格。
 * 数据与训练: 公开观察和固定种子接口检查；没有训练。
 * 本版改动: 带合法性检查的初始协议示例。
END */
let mapCache = null;
function freeCell(o, x, y) {
  if (!mapCache || y < 0 || y >= mapCache.length || x < 0 || x >= mapCache.length) return false;
  if (mapCache[y][x] !== '.' && mapCache[y][x] !== 'g') return false;
  return !o.rivals.some(r => r.cell && r.cell[0] === x && r.cell[1] === y);
}
function act(o) {
  if (o.map) mapCache = o.map;
  const commands = [];
  if (o.first) return {commands: [], speech: [], loadout: 'shield'};
  if (o.rivals.length > 0) {
    const r = o.rivals[0], dx = r.x - o.me.x, dy = r.y - o.me.y;
    const dir = Math.round((Math.atan2(dx, -dy) + 2 * Math.PI) / (Math.PI / 4)) % 8;
    commands.push({type: 'aim', dir: dir});
    if (o.me.ammo > 0 && o.me.fireCd === 0) commands.push({type: 'fire'});
  } else {
    const v = [[0,-1],[1,0],[0,1],[-1,0]][o.me.hull];
    const x = Math.floor(o.me.x)+v[0], y = Math.floor(o.me.y)+v[1];
    commands.push(freeCell(o,x,y) ? {type:'go'} : {type:'wait'});
  }
  return {commands: commands, speech: []};
}
```


规则树基线：首拍选择维修配置；然后瞄准最近可见席位，弹药充足且 `fireCd == 0` 时才开火；没有目标时只在下一格合法时前进。基线只用来说明规则和合法动作，不代表参赛强度。

```js
/* METHOD
 * 方法类别: 规则与状态机
 * 核心思路: 首拍选择维修配置，瞄准最近对手，只在下一格合法时移动。
 * 数据与训练: 仅使用公开观察；没有学习参数。
 * 本版改动: 增加维修配置、最近目标和合法性检查。
END */
let mapCache = null;
function freeCell(o, x, y) {
  if (!mapCache || y < 0 || y >= mapCache.length || x < 0 || x >= mapCache.length) return false;
  if (mapCache[y][x] !== '.' && mapCache[y][x] !== 'g') return false;
  return !o.rivals.some(r => r.cell && r.cell[0] === x && r.cell[1] === y);
}
function act(o) {
  if (o.map) mapCache = o.map;
  if (o.first) return {commands: [], speech: [], loadout: 'repair'};
  const commands = [];
  if (o.rivals.length) {
    let best=o.rivals[0], bestD=Infinity;
    for (const rival of o.rivals) { const d=(rival.x-o.me.x)**2+(rival.y-o.me.y)**2; if (d<bestD) {best=rival;bestD=d;} }
    const dir=Math.round((Math.atan2(best.x-o.me.x,-(best.y-o.me.y))+2*Math.PI)/(Math.PI/4))%8;
    commands.push({type:'aim',dir:dir});
    if (o.me.ammo > 0 && o.me.fireCd === 0) commands.push({type:'fire'});
  } else {
    const v=[[0,-1],[1,0],[0,1],[-1,0]][o.me.hull];
    const x=Math.floor(o.me.x)+v[0], y=Math.floor(o.me.y)+v[1];
    commands.push(freeCell(o,x,y) ? {type:'go'} : {type:'wait'});
  }
  return {commands:commands,speech:[]};
}
```

### 示例实测成绩

两个完整示例都通过源码传输检查并完成本地引擎整局运行。测试使用默认配置，示例放在 0 号席位，对手席位 1–3 使用内置 controller、rusher、sniper；固定种子为 17、29、43。名次从 1 开始；分数为引擎结果 `(3-rank_index)/3`。拒绝数只统计示例席位；每局故障数均为零。

|示例|种子|拍数|名次|分数|拒绝数|
|---|---:|---:|---:|---:|---:|
|最小|17|1200|2|0.666667|0|
|最小|29|1200|4|0.000000|3|
|最小|43|1200|2|0.666667|1|
|规则树|17|1200|2|0.666667|0|
|规则树|29|1200|4|0.000000|3|
|规则树|43|1200|2|0.666667|1|
|最小平均|—|1200|2.667|0.444444|1.333|
|规则树平均|—|1200|2.667|0.444444|1.333|

平均分数和拒绝数分别是三个固定种子的平均值。两个示例在发出命令前都检查弹药、冷却、可通行性和占用情况；本次拒绝率低于参考策略门槛，且每局故障数为零。

<a id="submission"></a>
## 12. 提交流程

先在比赛网页报名，再上传代码，一个账号一把 API 密钥。报名路径为 `POST /api/v1/competitions/{competition_id}/registration`，只接受带 CSRF 的登录网页会话；首次返回 `201`，重复调用返回 `200` 且不改动。

上传路径为 `POST /api/v1/competitions/{competition_id}/submissions`，版本查询为 `GET /api/v1/me/competitions/{competition_id}/versions`。 实际路径分别为 `POST /api/v1/competitions/<COMPETITION_ID>/registration`、`POST /api/v1/competitions/<COMPETITION_ID>/submissions`、`GET /api/v1/me/competitions/<COMPETITION_ID>/versions`。两者均支持账号 API 密钥或网页会话，网页会话上传须带 CSRF。上传 JSON 含 `source`（完整 JavaScript 字符串）和可选 `notes`，坦克省略 `role`。下面命令在网页报名后上传合法的最小程序并查询版本，只需替换两个尖括号占位符，并提供网页会话 Cookie 和 CSRF token 完成报名；密钥不要写进策略源码。

```sh
base='https://agx.cool/api/v1'
competition='<COMPETITION_ID>'
api_key='<ACCOUNT_API_KEY>'
csrf_token='csrf-from-your-web-session'
curl --fail-with-body -X POST \
  -b session.cookies -H "X-CSRF-Token: $csrf_token" \
  "$base/competitions/$competition/registration"
curl --fail-with-body -X POST \
  -H "Authorization: Bearer $api_key" \
  -H 'Content-Type: application/json' \
  --data '{"source":"function act(o){return {commands:[],speech:[]}}"}' \
  "$base/competitions/$competition/submissions"
curl --fail-with-body \
  -H "Authorization: Bearer $api_key" \
  "$base/me/competitions/$competition/versions"
```

上传成功返回 `201`，版本查询成功返回 `200`。source 上限为 4 MiB UTF-8（超出返回 `422`，`code=source_too_large`），notes 可选且最长 2000 字（超出返回 `422`），整体请求体上限为 13 MiB（超出返回 `413`，`code=source_request_too_large`）。限流返回 `429`，有 `Retry-After` 时遵守它；认证或权限错误为 `401/403`，不存在或不可访问的比赛返回 `404`，`409` 冲突须解决后再重试。上传可带 `Idempotency-Key`：新请求体使用新值，同一请求重试使用原值。校验通过的新代码作用于之后创建的对局，已有对局使用冻结代码；上传不重置天梯分。详见[API 参考](#/docs/common)。

<a id="simulator"></a>
## 13. 自建模拟器、蒸馏与强化学习

### 复刻状态机

平台不向参赛者提供本地模拟器。建议依次实现种子地图与出生、逐席观察、命令执行槽、移动、两次炮弹半拍、炸弹、伤害、补给、复活和计时器。先冻结所有到期观察，再按这些快照顺序调用策略，不是并行更新世界。四个独立上下文各自保留状态。没有经济、购买动作或加时。

精确复现需要兼容 Python 的种子随机流：地图种子字符串 `tank-v3-map:<seed>:<size>`，补给流 `tank-v3:<seed>`。地图旋转为 `(x,y) -> (n-1-y,x)`，地形阈值和连通检查见地图节。席位 s 的出生点编号为 `(s + seed % 4) % 4`，初始车身方向为 `(1 + spawn_index) % 4`，炮塔为 `(3 + 2 * spawn_index) % 8`。策略随机数使用独立的运行时种子流，不可替换为真实时钟。相同动作、种子和配置可复现模拟。

用整数起点、目的格和进度表示移动。启动当拍进度即增加到 1，世界位置为 `start + 0.5 + (destination-start) * progress/total`；`2*progress >= total` 时最近格切到目的格。普通转向消耗车身槽，故 `turn,go` 至少跨两拍；疾驰只让本拍第一个转向不占车身槽。被拒绝的命令仍消耗已分配的槽。

炮弹内部用双倍坐标 `(2*x+1,2*y+1)`，每拍按炮塔向量推进两次。命中要求两轴坐标差都严格小于 `HITBOX`，未反弹的炮弹不能打中自己。不同物主的炮弹在同点或交换位置时相消。地形接触前格为 `((2*hx+dx)//4,(2*hy+dy)//4)`，后格把加号换成减号；前格不实心时，斜穿角落只有两侧都实心才受阻。斜弹碰钢板时反转唯一受阻轴，两侧都实心或都不实心则反转两轴；直射停止。半拍末汇总地形伤害。穿甲弹首次接触可破坏地形后消耗一次穿透，包括角落同时阻挡的两格。

移动中放炸弹仍放在起点格，放置当拍也会减少引信。同拍爆炸读取地形快照；钢板挡射线，砖墙或土堆受一点地形伤害并阻止射线。坦克用起点和目的格共同检测爆炸。伤害先汇总再处理死亡：出生保护吸收全部，否则护盾吸收 `min(total, shieldHp)`，剩余伤害扣生命。非自身命中即使被吸收也累计伤害；致死拍所有非自身攻击者获得击杀，显示击杀者按伤害、较小席位选取。死亡清空移动、队列和效果。复活按排序后的 BFS 层搜索，可穿过非钢地形，选第一个可通行且未占用格；恢复生命与弹药、重置开火与装填计时和方向、给予出生保护，技能与炸弹冷却继续。

静止坦克拾取当前格补给：弹药补满并清除装填计时，维修加一点生命且不超上限，星核计数加一。星核和补给的周期、候选点见规则节。冷却与效果在拍末递减，激活当拍也递减；装填计时归零时补一发。复活当拍末出生保护也少一拍。最后重算视野。视线的 supercover 在角落任一侧不透明时即阻挡，与炮弹碰撞不同。

一致性检查应在固定种子下比较地图、逐席观察、动作、合法拒绝、事件、伤害与最终名次。坐标比较数值而非字符串：观察保留四位小数，回放坦克保留三位。整局须以 `time_limit` 或 `last_standing` 结束，不能把记录预算提前耗尽当完整对局。不要从观战帧推测隐藏观察。

### 训练数据与迭代

对局结束后可导出该局任意席位的 JSONL（training.jsonl）用于研究对手，受账号限速；详见[API 参考](#/docs/common)。

<a id="faq"></a>
## 14. 常见问题

1. **何时调用 `act`？** 存活、队列为空且距上次调用至少两拍时调用。
2. **一次能排多少条？** 最多 `MAX_COMMANDS` 条；超出使整个包故障。
3. **`fire` 没弹药怎么办？** 只拒绝该条并产生 `no_ammo` 事件，队列其余部分仍按规则处理。
4. **非法动作会怎样？** 命令包结构校验失败时，本次调用记故障并使用空队列，下一次调用照常进行；不能依赖非法包触发游戏内事件。
5. **移动为何持续多拍？** `go` 启动连续位置插值，普通为三拍，疾驰为两拍。
6. **地图为何有时缺失？** 只有首拍或地形版本改变时发送，策略应缓存上一版本。
7. **草丛是否绝对隐身？** 远处草丛目标隐藏，但相邻一格或开火后的暴露窗口仍可见。
8. **全局变量会清空吗？** 同一席位的调用之间会保留。命令包解析失败只影响本次调用；策略异常、超时或预算用尽会锁定本席策略，本局内不再恢复。
9. **装备何时选择？** 仅首个返回包读取 `loadout`，未知值按护盾处理。
10. **如何检查模拟器？** 固定种子运行，逐拍比较观察键、动作、事件、地形版本和最终 standings。
11. **排名何时更新？** 每局结算后更新。
12. **能否从 kit 改协议？** 不能；kit 只是把 `onIdle` 辅助接口转换为原始 `act(o)`。
13. **策略超时会怎样？** 按第 9 节离场并排在最后；看门狗卡死按参赛者自身原因作废并照常结算天梯分，责任席记一负、其余席不计入胜率；全席离场每席胜率记一负且不更新天梯分；仅解析失败不算离场，平台作废不计分也不计入胜率。
