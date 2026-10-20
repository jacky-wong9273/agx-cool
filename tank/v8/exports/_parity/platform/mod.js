// tank v8 decision net — inline weights, no runtime fetch.
// Non-finite hidden or logit, a broken layer shape, or a throw → {commands:[{type:'wait'}]}.
// No rule-policy fallback. FIRE_GUARD masks fire that is a steel dud or can bounce back.
const LOADOUT = "shield";
const FIRE_GUARD = false;
const ENGINE = "platform";
const WEIGHTS = {"fc1.weight": [-0.01612363,0.00011343796,-0.10549098,-0.05073307,-0.02991354,-0.18205038,-0.057659578,0.11639867,0.14135991,-0.06494535,-0.09422246,0.010670078,-0.014296041,0.008863169,-0.047325592,-0.0785776,0.09598099,0.007086222,0.07300775,-0.002225783,0.03483406,-0.04694906,0.06938349,-0.061282385,0.04877777,0.16650902,-0.0951104,-0.09554443,0.076204725,-0.16069975,-0.022940567,-0.043591026,0.01080733,-0.033928867,0.11366426,-0.044003747,-0.021942504,0.109084405,-0.04252156,-0.115061656,0.14664261,0.0045102173,-0.09566438,0.012629033,0.062076584,0.066795975,-0.13242902,-0.0923919,0.016811287,-0.11185817,0.012265054,-0.049124934,0.055390753,0.07426863,0.07225339,-0.0027927214,-0.12512025,-0.05994503,-0.059762776,-0.013427679,0.035627015,-0.021610595,-0.1372892,-0.05202267,-0.015932834,-0.1680634,0.024035212,-0.221614,-0.10090849,0.0040506767,0.01190896,-0.03376245,-0.0069441665,0.10580795,0.16782378,-0.01540001,0.033611227,0.06211138,-0.017266972,0.02879527,-0.0836721,-0.08197081,-0.008834782,0.16425334,0.026348157,-0.1397393,0.040573694,0.04601665,-0.06752319,-0.15027726,0.08814669,-0.05227279,-0.06728708,0.057537377,0.0028773884,-0.003898932,0.029067451,-0.08261262,0.05142613,0.04522797,-0.014248955,-0.04162809,-0.0028828245,-0.046747886,0.15758826,-0.09989539,-0.0760935,0.04735431,-0.11190578,-0.0798498,0.095214985,0.18274151,-0.073765405,-0.07296217,-0.023048036,-0.047035754,0.037467998,0.06037206,-0.10859172,0.0052824374,-0.11147208,-0.0029234455,-0.07505986,0.072361074,0.036058635,0.083688505,-0.012659248,0.011639395,0.02326955,0.13202828,-0.008038487,0.0030962564,0.00930001,0.04631344,-0.054569937,0.034827173,-0.040169023,-0.07655019,-0.0688516,-0.13161123,0.032562055,0.27536684,-0.0681478,-0.029429216,-0.031046294,-0.042643778,0.012666115,0.027758898,-0.0002623691,0.02912021,-0.0036082158,0.25925255,0.089463025,-0.057195365,-0.22238317,0.052681427,0.01354218,-0.106319025,0.058335792,-0.046290796,0.03447361,0.12554291,0.016889919,-0.06900153,-0.023179043,0.050634377,-0.082882844,0.049397018,-0.06622833,-0.09379419,-0.005450023,0.060055394,-0.008389775,0.064604156,-0.023126598,0.09470972,0.018353708,-0.07756827,0.04528142,0.081243314,-0.03535507,0.048711076,-0.1176254,-0.13363153,0.03298372,-0.015461795,0.026792511,-0.15981175,0.16996278,0.036364425,-0.020113483,-0.09078664,0.041429263,-0.1261081,-0.038764935,0.08571015,0.04783855,-0.019474065,-0.051373474,-0.009560197,-0.023209602,-0.012673513,-0.103408046,-0.03580146,-0.12817788,-0.039373238,-0.041950714,0.051194895,0.04489435,0.039259017,-0.05659745,0.07034001,-0.13934508,-0.19081236,0.055800296,0.043222737,-0.0067110346,-0.03952063,-0.1881405,0.08967056,-0.0417011,-0.030976003,-0.06851042,0.06629556,0.17599784,0.022324262,-0.012517071,-0.16635114,-0.025130784,0.030437568,0.007430704,0.020650322,0.034950115,0.10134057,0.021547852,0.048938435,-0.0014684548,-0.13812464,-0.09594421,-0.09115812,-0.023900047,-0.0072723436,-0.074261814,0.02302574,-0.02437698,-0.003986297,-0.067308225,-0.05279786,0.18084645,0.05632304,0.021991514,-0.02376064,-0.089432485,-0.025511965,-0.10524859,-0.038157742,-0.0363958,-0.06020924,0.11111855,-0.028046194,0.001776634,0.052068166,-0.06840122,-0.042075813,0.09269923,0.032124203,-0.056877065,0.1602023,-0.12351186,-0.12569904,-0.04983527,-0.10779478,0.0898467,-0.03941694,-0.09670105,-0.19145676,0.1364989,-0.019299936,-0.14494224,-0.036188513,-0.12659822,-0.08405123,0.045753736,0.079947956,-0.081508376,0.13855225,0.07101909,0.09297579,0.04584147,-0.025827765,-0.00884427,0.0008261171,0.009245792,0.051851157,0.032369267,-0.08641459,-0.0717866,0.04110631,-0.031196324,0.012457123,0.016941173,-0.054068424,-0.053833615,0.066644445,0.07184027,-0.07450223,0.07535263,-0.039517697,0.09958671,0.03773611,0.11793543,-0.23572178,0.1024756,-0.033702623,0.03533001,-0.0008932718,0.010561481,0.15028849,0.07358243,0.010672818,-0.039560646,0.14944959,0.19017497,0.08618973,0.010874755,-0.17970444,0.017888417,0.04466566,0.039027333,-0.108293444,0.04417693,-0.079307236,0.031143334,-0.03760734,-0.011325946,0.023507673,-0.07498146,-0.028167501,-0.053767644,0.06639852,-0.11587887,-0.16073133,-0.048794728,-0.25628597,0.095209114,0.13712253,0.07874384,0.08278772,-0.1756764,0.09436695,0.12278773,0.052946072,0.06517838,-0.10813383,-0.019097503,0.04211463,-0.024103489,0.0989642,-0.04031834,-0.18285865,0.023195302,-0.058796447,-0.029360902,-0.051390335,0.067769155,0.027688336,0.039875105,-0.038348164,-0.009027393,0.076441325,0.014948126,-0.025021633,-0.049960047,-0.094961144,0.1193988,0.13414997,-0.11873262,0.054068685,-0.028996676,0.075362414,-0.14799605,0.06760462,-0.013569881,0.022158641,-0.014351817,-0.09839041,0.07626347,0.043000817,0.048073154,-0.11672361,0.022602648,0.08309435,-0.16334589,-0.05287565,0.018820511,-0.04617789,-0.06253634,-0.030791096,-0.11149481,0.034789667,-0.07252046,-0.07534181,0.021941293,0.014808268,0.046500046,-0.05893473,0.026542004,-0.058526024,0.07643182,0.01935506,0.0011097284,-0.022520784,-0.02338455,0.029610522,-0.08433268,0.013338777,-0.063186005,0.030957555,-0.021573165,0.06481057,-0.0075180833,0.07511228,-0.17684947,0.06909186,-0.06416203,0.027994711,-0.01956959,-0.018513724,-0.06238429,0.013280616,-0.09242699,-0.054627277,0.09157563,0.067006044,-0.03363709,-0.006170506,-0.08894551,0.07367063,0.119157724,-0.060187653,-0.017868636,0.05666586,-0.013890885,0.05075367,0.11236012,-0.06190333,-0.00027896016,0.023890408,-0.0348062,-0.09558605,0.011135016,0.00689405,-0.023688765,-0.08272325,-0.066398904,0.048207913,0.1659662,0.06757983,-0.051376924,-0.11163145,-0.028760215,-0.08831978,0.0075051975,0.06525942,0.10709495,0.014341969,0.063388444,0.048792347,0.071928374,0.0137428455,-0.00022226569,0.05519284,0.024114456,-0.05613476,0.063800156,0.013571935,0.136544,-0.030307837,0.092341244,0.064629175,-0.15462738,0.156057,-0.107259504,-0.038675494,-0.018595906,0.03161268,-0.03207256,0.11435984,-0.0525283,-0.076163486,0.0282617,-0.093650505,0.06921683,-0.04870502,0.101349525,0.022389745,-0.1539921,-0.048184797,-0.14063261,-0.10185742,-0.12482997,-0.053435653,-0.058628198,0.0545184,-0.08744369,0.054199364,0.06552224,0.030888144,-0.06266479,-0.11895668,-0.046049654,-0.018689405,-0.022022925,-0.077192895,-0.04754884,0.06815727,0.023027707,0.033810765,0.09815759,-0.11143421,-0.04787968,0.1352802,-0.039205037,0.06493585,-0.076599374,-0.20423955,-0.07566422,0.14079393,-0.07135874,-0.06942166,0.08369801,0.027087525,-0.15951638,-0.030912917,-0.119121246,-0.075488076,0.0055718357,-0.024818884,0.036892258,-0.0056124097,-0.0924604,0.12258683,-0.006581176,0.071094364,0.123012245,0.015138293,-0.1465444,-0.05550584,-0.05954647,-0.06274868,0.14879158,0.049939815,-0.053455014,-0.10461077,-0.10116018,0.006359376,0.042820755,0.010280921,-0.075661145,0.0712425,0.10880256,0.037246373,0.013809243,-0.0137828505,-0.0073825256,-0.0701086,-0.038215417,-0.098901965,0.015863337,-0.07420437,-0.03110752,-0.06503892,-0.015900834,0.16872,-0.056277502,-0.006876251,-0.018947002,0.0918485,-0.08358919,0.13524225,0.14582177,-0.006879442,-0.025896003,-0.049915224,-0.031132277,-0.11535824,0.02953908,-0.12540184,0.041809697,0.12662774,-0.016732777,0.03377004,0.14468734,-0.05689183,-0.14764673,0.059915617,-0.0631856,-0.000660571,0.08996654,0.037746,0.008045805,-0.046366703,-0.015559722,0.016955856,0.108431235,0.017138641,0.075973354,0.006664256,-0.014907514,0.032669283,-0.06720895,0.07722598,-0.07939181,0.05046456,-0.13633214,-0.029099705,0.022774704,0.0317139,-0.025566002,0.053603336,-0.14402957,0.121482715,-0.13655834,-0.107590295,-0.04293278,0.09130403,0.00581498,0.04488302,-0.06550896,-0.016626107,0.011971465,0.044778876,-0.06213512,0.053330317,-0.12831059,-0.013233293,-0.07084573,0.07350007,0.07998224,0.017612806,0.061967876,-0.023740416,0.046534356,0.039441302,0.16946168,0.17291646,-0.030466042,0.008574782,0.05755319,-0.052080695,0.019593282,-0.026354708,-0.05260273,-0.1012869,-0.08185824,-0.12602437,0.103234455,-0.06148657,0.036626216,-0.04553204,0.0847639,0.032729514,0.012070523,0.03156643,0.008189884,0.1313873,-0.108861454,0.054737743,-0.0018303014,-0.084065996,0.030821694,0.06879366,-0.08200302,-0.028607573,0.04520497,-0.029273286,-0.0042811125,0.02784965,-0.039396852,-0.029043783,-0.01634507,0.046416588,-0.113556765,0.16011657,-0.08846412,-0.11378259,-0.11965354,-0.040118072,0.04260963,-0.044241685,-0.013313562,-0.036732268,0.07939012,-0.005004478,0.11126475,0.084768616,-0.037105463,0.10976718,-0.09991853,0.08836775,-0.05884543,0.013638081,0.03295641,-0.13264135,-0.053372413,-0.13557382,-0.024793286,-0.05727018,-0.068750635,0.05487924,0.048460506,-0.06702532,0.036213037,-0.06527001,-0.041952074,-0.15262963,0.025841227,0.0024999238,-0.070189446,-0.017142352,-0.012489319,0.07284515,-0.07770709,0.054091167,0.022505369,-0.010563514,-0.034862872,-0.080734536,0.01815538,0.0218569,-0.045628767,-0.087163106,-0.045913383,0.0154780075,-0.05651276,-0.12861301,-0.02700251,0.024132987,-0.07876881,0.12269424,-0.06893162,-0.18925065,-0.04542436,0.052164,0.15442589,-0.02778749,-0.05833083,-0.06929142,0.050341167,0.026344435,0.010096605,-0.016520072,-0.11107449,-0.0024398956,-0.0043324074,-0.20644782,-0.10826942,-0.0031052069,-0.022425469,-0.0053659435,-0.11905149,0.11386435,-0.0009204977,-0.05652476,0.16163166,0.014609479,0.1553029,-0.0012877658,-0.07288513,0.066735305,0.1377734,-0.021423602,0.027645992,0.050602954,-0.011793267,0.03539674,0.0015527917,-0.014957536,-0.04948981,-0.05295696,-0.07049817,-0.023889678,-0.06804949,-0.084158935,0.106673315,-0.16300158,0.011484839,-0.06010388,-0.07420449,0.011711553,0.044041265,0.03515303,-0.06276739,0.03879777,-0.15521447,-0.010208118,0.06403618,-0.02834112,-0.11856805,-0.0016462954,0.10998719,-0.06556066,0.05471612,-0.057105996,-0.034865443,-0.0781586,-0.011098205,-0.1606979,-0.079754874,0.061095804,-0.039332435,-0.033060443,0.07480987,-0.021438245,0.0090038255,0.20235296,-0.023101272,0.059258666,0.0164564,-0.13220583,0.124505274,0.01460833,0.09113828,0.04453166,-0.03246369,0.06184891,-0.021678705,-0.032282908,-0.0007719599,0.040193222,-0.21259679,0.013588833,-0.052500226,0.0005424283,-0.05325005,0.16202168,0.022580352,0.10319655,-0.054711916,0.08485679,0.017599028,0.029193223,0.066533804,-0.049367536,-0.08869819,0.13179316,0.10851616,0.08676782,-0.056912154,0.085005924,0.0932355,-0.037917364,0.026194872,0.1216358,-0.019057821,-0.01077615,-0.054072,-0.058827918,0.079051144,0.12378969,0.0024431765,0.055189826,-0.016762633,0.0074612796,0.03757691,-0.04504837,-0.09631211,-0.095016964,0.023486732,0.052323423,-0.10478546,0.1266663,-0.0067900536,0.06682693,0.050198317,0.017848842,0.16362892,0.15341659,-9.449413e-05,-0.06565827,0.05925852,0.06995854,0.027496433,0.0039779963,0.0966911,0.014146722,0.0057184184,-0.04408262,-0.106009096,-0.04184148,0.011516122,0.08163905,-0.0029889205,0.028091377,0.05957809,-0.057007823,0.039580554,-0.05407748,0.02309964,0.03504902,-0.047383476,-0.10310452,0.13904563,-0.06464695,0.0028569736,0.035488516,0.090003796,-0.057010215,-0.041917972,-0.15651765,0.04358062,-0.19386838,-0.090726174,0.024960432,-0.019859618,-0.060175672,-0.12452645,-0.023948835,-0.03237464,0.0552249,-0.018087817,0.024262665,-0.053303022,0.09923499,0.04768803,-0.051091067,-0.10875191,-0.012157339,-0.1027505,-0.015770504,0.05105269,0.021858266,0.03834124,0.015117198,-0.057814017,-0.12916937,-0.08682914,-0.07639405,-0.008268764,0.06818556,-0.04239552,-0.0018236731,0.05982584,0.028523175,0.13455021,0.016416185,0.024907086,-0.005126571,0.046284992,0.188614,-0.09759546,-0.024659364,-0.060837656,-0.040656295,0.00645223,0.14798084,-0.079674564,0.08070737,-0.006382625,-0.01580118,0.00871886,-0.077333555,-0.005120023,0.17633355,-0.027246417,0.02877103,0.0015442963,-0.05730954,-0.031279124,0.009431397,0.052446954,0.017354604,-0.009063772,-0.09379531,-0.08097395,-0.13587154,0.006581408,0.021268493,0.099952,0.043468323,-0.030446125,-0.064019546,0.033016417,0.02363474,-0.14590369,0.009426828,-0.028316759,0.09765163,-0.09441993,0.09569246,0.020599376,-0.044357814,-0.052031074,-0.014071869,0.05977281,0.08849962,-0.09072922,-0.010849742,0.08560374,-0.1940539,0.049298555,0.036625948,0.09869693,0.004767956,-0.14722702,-0.00864004,0.06227034,0.112799,0.10598258,0.059458952,-0.049356654,-0.0071767815,0.05021869,-0.012758105,-0.058624685,0.007869539,0.00016602852,0.006383686,-0.061194815,0.11302679,0.06468469,-0.023987684,-0.061737806,-0.17101656,0.026243815,0.061826672,-0.005864375,0.030209629,0.103398465,0.02205117,0.03436725,0.0084757265,-0.07026686,-0.080720216,-0.08431269,-0.037052948,-0.014147073,-0.19424908,-0.02548672,-0.059854265,-0.014099816,-0.024383588,-0.004737883,-0.0572859,-0.1214169,-0.00079116237,0.03143249,-0.08168515,-0.01019199,-0.04788882,-0.13631526,0.039035864,-0.029310243,-0.008504034,0.022904312,-0.09998869,0.022968862,-0.13388902,0.004079977,-0.070454836,0.04209739,-0.00946573,0.1518211,0.05081048,0.13033536,-0.16569848,0.15458524,0.056987505,-0.01948993,0.09997709,0.094878234,0.026322672,-0.0485607,0.069561325,-0.07344892,0.072219126,0.03854059,0.028026842,0.005720171,-0.038155034,0.07178355,-0.017887818,0.09142122,0.045765005,0.05807021,-0.0398283,-0.06474884,-0.08236029,0.038941342,-0.14004035,-0.034100898,-0.09156034,0.042670652,0.17217456,0.030843828,-0.0061924197,-0.029788386,0.06795961,-0.1406185,-0.18669362,0.031201685,0.042360313,0.034057006,0.066745974,-0.0717534,0.065656215,-0.029018303,0.12559514,-0.12726192,0.021006858,-0.13959453,-0.008529543,-0.08435405,-0.055320587,-0.050014526,0.17222852,0.017210986,0.009240777,0.009214892,-0.15111284,-0.013769049,0.029803516,0.001675528,-0.044522267,-0.15081312,-0.0870853,0.16221784,-0.12347362,-0.085592456,-0.07954048,0.08438887,0.00900745,0.07073317,0.041109163,-0.039532926,4.905419e-06,0.050357956,-0.088441,-0.0620406,0.011504525,0.0666705,0.00980656,-0.069461435,-0.02627889,0.0729931,0.017699135,-0.046266124,0.030406231,-0.07748558,0.042659577,-0.036945127,0.01949135,0.14320168,-0.11703127,-0.073623404,-0.13690834,0.0014032247,-0.013498418,0.05004964,0.085171886,-0.04260226,-0.0511114,0.07310703,0.04119322,0.023750199,0.038304254,0.063309245,-0.09343905,0.018395659,0.06146585,0.04411447,0.061030246,0.06702372,-0.016434183,-0.116452396,0.02923469,-0.005377607,-0.04207822,0.089518495,-0.11324693,-0.045972586,0.11634623,0.012226956,-0.013966028,-0.02378708,0.05451431,-0.10176995,0.09438021,0.10433747,-0.032568134,-0.045508873,0.16603027,0.025242422,-0.03790223,-0.025762565,0.045701284,-0.0029462308,0.132228,0.021298915,-0.0074294307,-0.0032480902,0.14141954,-0.14992954,-0.022686906,0.06325109,-0.012221883,0.16775852,0.003546617,0.033465162,0.05866118,-0.072851844,0.013587682,-0.03849382,-0.00025136536,-0.06440301,0.03524855,-0.058300633,0.11207653,-0.03841326,-0.011016065,0.05489821,-0.02003687,-0.018616928,0.030402053,0.12145024,-0.024307318,-0.0044258866,0.029340202,-0.044046577,0.013417662,-0.06103805,0.040865365,-0.0045867423,-0.047231797,-0.05829886,-0.028988456,-0.06648505,0.0049485513,0.025333531,-0.03341502,0.00877958,-0.0025190164,0.067620195,0.06523356,0.2006726,-0.02337131,-0.06819197,-0.0072485986,-0.078897946,0.01887434,-0.06419771,-0.010670044,0.07173575,-0.07945803,0.017611433,0.033036105,-0.0559717,-0.08200198,-0.060256597,0.031457912,-0.022076244,-0.11258134,-0.029760957,0.052004356,0.07978538,0.002043032,-0.042882774,-0.123658895,0.10565161,-0.052736923,0.06568827,0.037241336,0.08308567,-0.042062283,0.06850377,0.0858083,0.0026664506,0.067173064,0.03661318,-0.0047303634,0.06612278,0.11987354,0.11271973,0.2020877,0.04015682,0.042217806,-0.12708044,-0.0016776328,0.029730843,-0.05438813,0.12711403,-0.066491686,-0.11424893,0.01670742,-0.11852383,-0.07711037,-0.16666709,-0.044701766,-0.088961385,0.06531494,0.00897584,0.10848526,0.042762388,-0.010367746,0.0040867524,-0.072186545,0.08376498,-0.07916252,-0.062829316,-0.07504416,-0.0004440771,0.010170487,-0.01319122,0.032187745,0.026651157,0.026493393,0.01015187,-0.020617144,0.027896592,0.004571898,-0.06126492,0.09409858,-0.13295163,0.026163112,0.04035422,-0.12403545,0.018473893,-0.053676765,-0.11752976,-0.045482587,-0.067786604,-0.03097966,-0.09826511,-0.13885458,0.07034853,-0.08518204,-0.14348184,-0.08783678,-0.02925308,-0.117310986,-0.084770516,-0.002830561,-0.16511764,-0.052736945,-0.0951436,-0.039686806,-0.014158454,-0.01934859,0.19544403,-0.14837444,0.010971726,-0.12709686,-0.07768702,-0.13807759,-0.013907171,0.16865554,0.12626196,-0.072795615,-0.12974583,-0.11001287,-0.11724975,-0.018248005,0.06148014,-0.025258929,0.042055015,-0.0042470996,0.0032968256,-0.14483579,-0.05564181,0.017176433,0.039222937,-0.13129827,-0.05672928,0.062509105,0.004079914,-0.0046879584,0.019165853,0.10223166,-0.03396476,-0.1327381,-0.036700428,-0.044491276,0.08115975,0.018409537,0.101131834,0.009558476,0.07943192,-0.049869906,0.020665681,-0.061997958,0.11873572,-0.083796024], "fc1.weight_shape": [4, 348], "fc1.bias": [0,0,0,0], "fc1.bias_shape": [4], "fc2.weight": [-0.27428654,0.0007598851,-0.6301529,-0.29276407,0.21588486,0.63622224,-0.8463332,0.10172016,1.0617929,-0.2102629,0.07367291,0.95452553,0.45852777,-0.5144985,-0.8603984,1.0357656], "fc2.weight_shape": [4, 4], "fc2.bias": [0,0,0,0], "fc2.bias_shape": [4], "move.weight": [0.0042113573,-0.013073598,-0.030961594,0.014411727,-0.015074975,-0.0026565357,0.018901063,0.0071627204,-0.0019937842,0.00048291462,0.0032778473,0.0009451009,0.0060162786,0.00307014,0.0005652799,-0.020039424,-0.0030074068,0.008247199,-0.010734674,0.020704586], "move.weight_shape": [5, 4], "move.bias": [0,0,0,0,0], "move.bias_shape": [5], "aim.weight": [-0.0026485156,0.0007277795,0.00839783,-0.0060943183,0.00037136927,-0.0039813966,-0.004583855,0.01020969,0.0006245086,0.0147050945,-0.024113111,0.011332777,-0.007570568,-0.009371204,-0.009343543,0.003718316,0.016765932,0.008866676,0.0029269606,-0.012611136,0.0073996084,0.0036844367,0.012261061,-0.011002342,0.0018508345,-0.00021595042,0.003663634,-0.005793516,0.008374046,-0.011851498,0.010490289,0.021596896], "aim.weight_shape": [8, 4], "aim.bias": [0,0,0,0,0,0,0,0], "aim.bias_shape": [8], "fire.weight": [-0.009465253,-0.0021502299,-0.007844058,0.005706703,0.0009833769,0.029520052,-0.0012490688,-0.014798965], "fire.weight_shape": [2, 4], "fire.bias": [0,0], "fire.bias_shape": [2], "util.weight": [-0.0072614537,0.008455102,0.014527117,0.014312568,0.02087526,0.0051766373,-0.008375107,0.003528746,-0.0017508876,-0.0017633616,0.0013269458,-0.0045012943], "util.weight_shape": [3, 4], "util.bias": [0,0,0], "util.bias_shape": [3], "loadout.weight": [0.020261602,-0.011428639,-0.0132305985,-0.0027372942,0.0019610254,-0.014715182,0.0080432715,-0.0082522305,-0.01354016,-0.006486384,0.0049808174,-0.0072453837,0.0003108531,-0.0011326454,0.004887805,0.00031264045], "loadout.weight_shape": [4, 4], "loadout.bias": [0,0,0,0], "loadout.bias_shape": [4], "value.weight": [-0.030187786,0.00635914,0.003973575,-0.007910922], "value.weight_shape": [1, 4], "value.bias": [0], "value.bias_shape": [1]};

// Shared v8 policy runtime. Training's features.py / actions.py are the schema;
// this file is the AGX drop-in. Parity tests keep the two on the same numbers.
// WEIGHTS, LOADOUT, FIRE_GUARD, and ENGINE are injected by the exporter above this file.

var HEAD4 = [[0, -1], [1, 0], [0, 1], [-1, 0]];
var HEAD8 = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];
var LOADOUT_NAMES = ["shield", "boost", "pierce", "cloak"];
var TILES = [".", "g", "w", "s", "b", "m"];
var EVENT_KINDS = ["hit_taken", "hit_dealt", "pickup", "died", "respawn", "kill", "rejected"];
var MAX_TICKS = 1200, MAX_HP = 3, MAX_AMMO = 4, FIRE_CD = 5, SKILL_CD = 120, RELOAD = 12;
var LIVES = 3, BOMB_CD = 40, SHIELD_TIME = 30, SHIELD_HP = 2, CLOAK_TIME = 40;
var BOOST_TIME = 40, GUARD_TIME = 20, PIERCE_TIME = 60, BOMB_FUSE = 20;
var CELL_UNITS = 6, SPEED_NORMAL = 2, SPEED_BOOST = 3;
var FEAT_KILLS = 10, FEAT_STARS = 10, FEAT_SCORE = 60;
var RIVAL_SLOTS = 3, PICKUP_SLOTS = 8, SHELL_SLOTS = 6, BOMB_SLOTS = 4, MAP_R = 2;
var MAX_BOUNCES = 2, GUARD_STEPS = 63;
// A net trained on the v8.2 engine keeps its encoding (features.effect_times)
// and move mask (actions.blocked_cell).
var ENGINE_V82 = typeof ENGINE !== "undefined" && ENGINE === "v8.2";
if (ENGINE_V82) { CLOAK_TIME = 30; BOOST_TIME = 30; PIERCE_TIME = 30; }

function effectOf(effects, key) {
  if (!effects) return 0;
  var v = effects[key];
  return v ? +v : 0;
}

function cheb(ax, ay, bx, by) {
  var dx = ax - bx, dy = ay - by;
  if (dx < 0) dx = -dx;
  if (dy < 0) dy = -dy;
  return dx > dy ? dx : dy;
}

function encodeObs(obs) {
  var size = +obs.size || 21;
  var me = obs.me || {};
  var mx = +me.x, my = +me.y;
  var cell = me.cell || [Math.floor(mx), Math.floor(my)];
  var cx = +cell[0], cy = +cell[1];
  var effects = me.effects || {};
  var skill = me.skill || "";
  var center = obs.center || [size / 2, size / 2];
  var rows = obs.map || null;
  var v = [];
  v.push((+obs.tick || 0) / MAX_TICKS);
  for (var li = 0; li < LOADOUT_NAMES.length; li++) v.push(skill === LOADOUT_NAMES[li] ? 1 : 0);
  v.push(mx / size, my / size, (+me.hull || 0) / 3, (+me.turret || 0) / 7);
  v.push((+me.hp || 0) / MAX_HP, (+me.ammo || 0) / MAX_AMMO, (+me.fireCd || 0) / FIRE_CD);
  v.push((+me.skillCd || 0) / SKILL_CD, (+me.reload || 0) / RELOAD, (+me.lives || 0) / LIVES);
  v.push(me.moving ? 1 : 0, (+me.bombCd || 0) / BOMB_CD, me.bombActive ? 1 : 0);
  v.push(effectOf(effects, "shield") / SHIELD_TIME, (+me.shieldHp || 0) / SHIELD_HP);
  v.push(effectOf(effects, "cloak") / CLOAK_TIME, effectOf(effects, "boost") / BOOST_TIME);
  v.push(effectOf(effects, "spawn_guard") / GUARD_TIME);
  var pierce = effectOf(effects, "pierce") / PIERCE_TIME;
  if (me.pierce && pierce < 1) pierce = 1;
  v.push(pierce);
  v.push((+me.kills || 0) / FEAT_KILLS, (+me.stars || 0) / FEAT_STARS, (+me.deaths || 0) / LIVES);
  v.push((+me.score || 0) / FEAT_SCORE, ((+center[0]) - mx) / size, ((+center[1]) - my) / size);

  var rivals = [];
  var rawR = obs.rivals || [];
  for (var i = 0; i < rawR.length; i++) {
    var r = rawR[i];
    var rx = +r.x, ry = +r.y;
    rivals.push([cheb(mx, my, rx, ry), +r.seat || 0, r, rx, ry]);
  }
  rivals.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
  for (var rs = 0; rs < RIVAL_SLOTS; rs++) {
    if (rs >= rivals.length) { for (var z = 0; z < 13; z++) v.push(0); continue; }
    var item = rivals[rs];
    r = item[2]; rx = item[3]; ry = item[4];
    var ef = r.effects || {};
    var rc = r.cell || [Math.floor(rx), Math.floor(ry)];
    v.push(1, (rx - mx) / size, (ry - my) / size, (+r.hull || 0) / 3, (+r.turret || 0) / 7);
    v.push((+r.hp || 0) / MAX_HP, r.moving ? 1 : 0);
    v.push(effectOf(ef, "shield") / SHIELD_TIME, effectOf(ef, "cloak") / CLOAK_TIME);
    v.push(effectOf(ef, "boost") / BOOST_TIME, effectOf(ef, "spawn_guard") / GUARD_TIME);
    v.push(effectOf(ef, "pierce") / PIERCE_TIME);
    v.push(cheb(+rc[0], +rc[1], cx, cy) / size);
  }

  var picks = [];
  var rawP = obs.pickups || [];
  for (i = 0; i < rawP.length; i++) {
    var p = rawP[i];
    var px, py, kind;
    if (p && p.kind !== undefined && !p.length) { px = +p.x; py = +p.y; kind = p.kind; }
    else { kind = p[0]; px = +p[1]; py = +p[2]; }
    picks.push([cheb(mx, my, px, py), kind, px, py]);
  }
  picks.sort(function (a, b) { return a[0] - b[0]; });
  for (var ps = 0; ps < PICKUP_SLOTS; ps++) {
    if (ps >= picks.length) { for (z = 0; z < 6; z++) v.push(0); continue; }
    kind = picks[ps][1]; px = picks[ps][2]; py = picks[ps][3];
    v.push(1, kind === "star" ? 1 : 0, kind === "repair" ? 1 : 0, kind === "ammo" ? 1 : 0, (px - mx) / size, (py - my) / size);
  }

  var shells = [];
  var mySeat = +me.seat || 0;
  var rawS = obs.shells || [];
  for (i = 0; i < rawS.length; i++) {
    var s = rawS[i];
    var sx, sy, direc, owner;
    if (s && s.dir !== undefined && s.length === undefined) { sx = +s.x; sy = +s.y; direc = +s.dir; owner = +s.owner; }
    else { sx = +s[0]; sy = +s[1]; direc = +s[2]; owner = +s[3]; }
    shells.push([cheb(mx, my, sx, sy), sx, sy, direc, owner]);
  }
  shells.sort(function (a, b) { return a[0] - b[0]; });
  for (var ss = 0; ss < SHELL_SLOTS; ss++) {
    if (ss >= shells.length) { for (z = 0; z < 7; z++) v.push(0); continue; }
    sx = shells[ss][1]; sy = shells[ss][2]; direc = shells[ss][3]; owner = shells[ss][4];
    var h = (direc >= 0 && direc <= 7) ? HEAD8[direc] : [0, 0];
    var closing = (h[0] * (mx - sx) + h[1] * (my - sy)) / (size > 0 ? size : 1);
    v.push(1, (sx - mx) / size, (sy - my) / size, h[0], h[1], owner === mySeat ? 0 : 1, closing);
  }

  var bombs = [];
  var rawB = obs.bombs || [];
  for (i = 0; i < rawB.length; i++) {
    var b = rawB[i];
    var bx, by, fuse;
    if (b && b.fuse !== undefined && b.length === undefined) { bx = +b.x; by = +b.y; fuse = +b.fuse; }
    else { bx = +b[0]; by = +b[1]; fuse = +b[2]; }
    bombs.push([cheb(mx, my, bx, by), bx, by, fuse]);
  }
  bombs.sort(function (a, b) { return a[0] - b[0]; });
  for (var bs = 0; bs < BOMB_SLOTS; bs++) {
    if (bs >= bombs.length) { for (z = 0; z < 4; z++) v.push(0); continue; }
    v.push(1, (bombs[bs][1] - mx) / size, (bombs[bs][2] - my) / size, bombs[bs][3] / BOMB_FUSE);
  }

  var side = MAP_R * 2 + 1;
  if (!rows) {
    for (z = 0; z < side * side * TILES.length; z++) v.push(0);
  } else {
    for (var dy = -MAP_R; dy <= MAP_R; dy++) {
      for (var dx = -MAP_R; dx <= MAP_R; dx++) {
        var x = cx + dx, y = cy + dy;
        var ch = "s";
        if (y >= 0 && y < rows.length && x >= 0 && x < rows[y].length) ch = rows[y].charAt(x);
        var idx = 3;
        for (var ti = 0; ti < TILES.length; ti++) if (TILES[ti] === "s") idx = ti;
        for (var tj = 0; tj < TILES.length; tj++) if (TILES[tj] === ch) idx = tj;
        for (ti = 0; ti < TILES.length; ti++) v.push(ti === idx ? 1 : 0);
      }
    }
  }

  var boardMap = {};
  var rawBoard = obs.board || [];
  for (i = 0; i < rawBoard.length; i++) {
    var row = rawBoard[i];
    if (row.seat !== undefined && row.length === undefined) boardMap[row.seat] = row;
    else boardMap[row[0]] = { score: row[1], lives: row[2], alive: row[3] };
  }
  for (var seat = 0; seat < 4; seat++) {
    var br = boardMap[seat] || { score: 0, lives: 0, alive: 0 };
    var sc = br.score !== undefined ? +br.score : 0;
    var lv = br.lives !== undefined ? +br.lives : 0;
    var al = br.alive ? 1 : 0;
    v.push(sc / FEAT_SCORE, lv / LIVES, al, seat === mySeat ? 1 : 0);
  }
  var happened = {};
  for (i = 0; i < EVENT_KINDS.length; i++) happened[EVENT_KINDS[i]] = 0;
  var evs = obs.events || [];
  for (i = 0; i < evs.length; i++) {
    var kind = evs[i].type !== undefined && evs[i].length === undefined ? evs[i].type : evs[i][0];
    if (happened[kind] !== undefined) happened[kind] = 1;
  }
  for (i = 0; i < EVENT_KINDS.length; i++) v.push(happened[EVENT_KINDS[i]]);
  return v;
}

function cellOf(obs) {
  var me = obs.me;
  if (me.cell) return [me.cell[0] | 0, me.cell[1] | 0];
  return [Math.floor(+me.x), Math.floor(+me.y)];
}

// actions.blocked_cell: a rival holds its cell and, mid-move, the cell it left.
// On the v8.2 engine: a rival's cell only, and bombs block.
function blockedCell(obs, x, y) {
  var rows = obs.map;
  var size = +obs.size || (rows ? rows.length : 0);
  if (x < 0 || y < 0 || x >= size || y >= size) return true;
  if (!rows) return true;
  var ch = rows[y].charAt(x);
  if (ch !== "." && ch !== "g") return true;
  var rivals = obs.rivals || [];
  for (var i = 0; i < rivals.length; i++) {
    var r = rivals[i];
    var rc = r.cell || [Math.floor(+r.x), Math.floor(+r.y)];
    var rx = rc[0] | 0, ry = rc[1] | 0;
    if (rx === x && ry === y) return true;
    if (r.moving && !ENGINE_V82) {
      var d = HEAD4[(((+r.hull || 0) % 4) + 4) % 4];
      if (rx - d[0] === x && ry - d[1] === y) return true;
    }
  }
  if (ENGINE_V82) {
    var bombs = obs.bombs || [];
    for (i = 0; i < bombs.length; i++) {
      var b = bombs[i];
      var bx = b.length === undefined ? +b.x : +b[0];
      var by = b.length === undefined ? +b.y : +b[1];
      if (Math.floor(bx) === x && Math.floor(by) === y) return true;
    }
  }
  return false;
}

function legalMasks(obs) {
  var me = obs.me;
  var c = cellOf(obs);
  var move = [1];
  for (var face = 0; face < 4; face++) {
    move.push(blockedCell(obs, c[0] + HEAD4[face][0], c[1] + HEAD4[face][1]) ? 0 : 1);
  }
  var fire = [1, ((+me.ammo || 0) >= 1 && (+me.fireCd || 0) <= 0) ? 1 : 0];
  var util = [1, (+me.skillCd || 0) <= 0 ? 1 : 0, ((+me.bombCd || 0) <= 0 && !me.bombActive) ? 1 : 0];
  var aim = [1, 1, 1, 1, 1, 1, 1, 1];
  var bombOk = (+me.bombCd || 0) <= 0 && !me.bombActive;
  var bomb = [1, bombOk ? 1 : 0];
  var cast = [1, (+me.skillCd || 0) <= 0 ? 1 : 0];
  return { move: move, aim: aim, fire: fire, util: util, bomb: bomb, cast: cast };
}

// tank/v8/ricochet.py, one cell of shell flight on static terrain.
function tileOf(rows, x, y) {
  if (!rows || y < 0 || x < 0 || y >= rows.length) return "s";
  var row = rows[y];
  if (typeof row !== "string" || x >= row.length) return "s";
  return row.charAt(x);
}

function solidTile(ch) {
  return ch === "s" || ch === "b" || ch === "m";
}

function dirOf(dx, dy) {
  for (var i = 0; i < 8; i++) if (HEAD8[i][0] === dx && HEAD8[i][1] === dy) return i;
  return 0;
}

// [x, y, dir, bounces, outcome, struckX, struckY]. outcome 0 fly, 1 bounce,
// 2 stop. struck is only set on a stop that hit a tile.
function shellStep(rows, x, y, d, b) {
  var dx = HEAD8[d][0], dy = HEAD8[d][1];
  var ax = x + dx, ay = y + dy;
  var a = tileOf(rows, ax, ay), aSolid = solidTile(a);
  if (dx === 0 || dy === 0) {
    if (aSolid) return [x, y, d, b, 2, ax, ay];
    return [ax, ay, d, b, 0];
  }
  var xt = tileOf(rows, x + dx, y), yt = tileOf(rows, x, y + dy);
  var xSolid = solidTile(xt), ySolid = solidTile(yt);
  if (!aSolid && !(xSolid && ySolid)) return [ax, ay, d, b, 0];
  var steel = aSolid ? a === "s" : (xt === "s" || yt === "s");
  if (!steel || b >= MAX_BOUNCES) return aSolid ? [x, y, d, b, 2, ax, ay] : [x, y, d, b, 2];
  if (aSolid && xSolid && !ySolid) return [x, y + dy, dirOf(-dx, dy), b + 1, 1];
  if (aSolid && ySolid && !xSolid) return [x + dx, y, dirOf(dx, -dy), b + 1, 1];
  return [x, y, dirOf(-dx, -dy), b + 1, 1];
}

function openedRows(rows, x, y) {
  var out = rows.slice();
  out[y] = out[y].substring(0, x) + "." + out[y].substring(x + 1);
  return out;
}

function breakable(ch) {
  return ch === "b" || ch === "m";
}

// ricochet.squeeze_sides: X and Y when a diagonal stops between two breakables.
function squeezeSides(rows, x, y, d) {
  var dx = HEAD8[d][0], dy = HEAD8[d][1];
  if (!dx || !dy || solidTile(tileOf(rows, x + dx, y + dy))) return [];
  if (breakable(tileOf(rows, x + dx, y)) && breakable(tileOf(rows, x, y + dy))) return [[x + dx, y], [x, y + dy]];
  return [];
}

// A pierce shell breaks through the first brick or mound it would stop on,
// or both sides of a squeeze.
function fireHazard(rows, cx, cy, d, foot, pierce) {
  var first = shellStep(rows, cx, cy, d, 0);
  if (first[4] === 2 && first.length > 5 && tileOf(rows, first[5], first[6]) === "s") return true;
  var x = cx, y = cy, b = 0;
  for (var k = 0; k < GUARD_STEPS; k++) {
    var st = shellStep(rows, x, y, d, b);
    if (st[4] === 2) {
      if (!pierce) break;
      if (st.length > 5) {
        if (!breakable(tileOf(rows, st[5], st[6]))) break;
        rows = openedRows(rows, st[5], st[6]);
        x = st[5]; y = st[6];
      } else {
        var sides = squeezeSides(rows, x, y, d);
        if (!sides.length) break;
        for (var s = 0; s < sides.length; s++) rows = openedRows(rows, sides[s][0], sides[s][1]);
        x += HEAD8[d][0]; y += HEAD8[d][1];
      }
      pierce = false;
    } else {
      x = st[0]; y = st[1]; d = st[2]; b = st[3];
    }
    if (b > 0) {
      for (var i = 0; i < foot.length; i++) if (foot[i][0] === x && foot[i][1] === y) return true;
    }
  }
  return false;
}

function guardOn() {
  return typeof FIRE_GUARD !== "undefined" && FIRE_GUARD === true;
}

function floorDiv(a, b) {
  return Math.floor(a / b);
}

// actions._shot_cells: where the fire can leave from. The hull center's cell
// at the fire tick (the one being entered on a boundary); fire waits a tick
// behind an aim and one more behind a skill or bomb while a move slides on.
function shotCells(obs, aim) {
  var me = obs.me, dest = cellOf(obs), x = me.x, y = me.y;
  if (!me.moving || typeof x !== "number" || typeof y !== "number" || !isFinite(x) || !isFinite(y)) return [dest];
  var d = HEAD4[(((+me.hull || 0) % 4) + 4) % 4], dx = d[0], dy = d[1];
  var half = CELL_UNITS / 2;
  var left = Math.round(CELL_UNITS * Math.abs(dx ? dest[0] + 0.5 - x : dest[1] + 0.5 - y));
  var boost = effectOf(me.effects, "boost");
  var speed = boost > 0 ? SPEED_BOOST : SPEED_NORMAL;
  var wait = (aim === undefined || ((aim % 8) + 8) % 8 === ((+me.turret || 0) % 8)) ? 0 : 1;
  var out = [];
  for (var delay = wait; delay <= wait + 1; delay++) {
    var r = Math.max(0, left - delay * speed), cell;
    if (r === 0) cell = dest;
    else {
      var ux = dest[0] * CELL_UNITS + half - dx * r, uy = dest[1] * CELL_UNITS + half - dy * r;
      cell = [floorDiv(2 * ux + dx, 2 * CELL_UNITS), floorDiv(2 * uy + dy, 2 * CELL_UNITS)];
    }
    var seen = false;
    for (var i = 0; i < out.length; i++) if (out[i][0] === cell[0] && out[i][1] === cell[1]) seen = true;
    if (!seen) out.push(cell);
  }
  return out;
}

// actions.guarded_fire: no fire when the shot is a dud on steel or its path,
// after a bounce, enters the shot's cell, this cell, or the move's cell.
function guardedFire(obs, move, aim, fire) {
  if (!fire[1] || !obs.map) return fire;
  var origins = shotCells(obs, aim);
  var c = cellOf(obs);
  var foot = origins.slice();
  foot.push(c);
  if (move >= 1 && move <= 4) foot.push([c[0] + HEAD4[move - 1][0], c[1] + HEAD4[move - 1][1]]);
  var d = ((aim % 8) + 8) % 8;
  for (var i = 0; i < origins.length; i++) {
    if (fireHazard(obs.map, origins[i][0], origins[i][1], d, foot, obs.me.pierce === true)) return [1, 0];
  }
  return fire;
}

function turnCommands(hull, face) {
  var cmds = [];
  var h = ((hull % 4) + 4) % 4;
  face = ((face % 4) + 4) % 4;
  for (var k = 0; k < 4 && h !== face; k++) {
    if ((face - h + 4) % 4 === 3) { cmds.push({ type: "turn", side: "left" }); h = (h + 3) % 4; }
    else { cmds.push({ type: "turn", side: "right" }); h = (h + 1) % 4; }
  }
  return cmds;
}

function commandsFromHeads(obs, move, aim, fire, util) {
  var me = obs.me;
  var legal = legalMasks(obs);
  move |= 0; aim |= 0; fire |= 0; util |= 0;
  if (move < 0 || move > 4 || !legal.move[move]) move = 0;
  if (aim < 0 || aim > 7) aim = (+me.turret || 0) % 8;
  if (guardOn()) legal.fire = guardedFire(obs, move, aim, legal.fire);
  if (fire < 0 || fire > 1 || !legal.fire[fire]) fire = 0;
  if (util < 0 || util > 2 || !legal.util[util]) util = 0;
  var cmds = [];
  if (util === 1) cmds.push({ type: "skill" });
  else if (util === 2) cmds.push({ type: "bomb" });
  if (aim !== (+me.turret || 0)) cmds.push({ type: "aim", dir: aim });
  if (fire === 1) cmds.push({ type: "fire" });
  if (move === 0) cmds.push({ type: "wait" });
  else {
    var face = move - 1;
    var turns = turnCommands(+me.hull || 0, face);
    for (var i = 0; i < turns.length; i++) cmds.push(turns[i]);
    var c = cellOf(obs);
    if (blockedCell(obs, c[0] + HEAD4[face][0], c[1] + HEAD4[face][1])) cmds.push({ type: "wait" });
    else cmds.push({ type: "go" });
  }
  if (cmds.length > 16) cmds = cmds.slice(0, 16);
  var safe = [];
  var hull = +me.hull || 0;
  var pos = cellOf(obs);
  for (i = 0; i < cmds.length && safe.length < 16; i++) {
    var cmd = cmds[i];
    if (cmd.type === "aim") {
      if (typeof cmd.dir !== "number" || cmd.dir < 0 || cmd.dir > 7) continue;
    }
    if (cmd.type === "go") {
      var d = HEAD4[((hull % 4) + 4) % 4];
      if (blockedCell(obs, pos[0] + d[0], pos[1] + d[1])) { safe.push({ type: "wait" }); continue; }
    }
    if (cmd.type === "turn") {
      if (cmd.side === "left") hull = (hull + 3) % 4;
      else if (cmd.side === "right") hull = (hull + 1) % 4;
      else continue;
    }
    safe.push(cmd);
  }
  if (!safe.length) safe = [{ type: "wait" }];
  return safe;
}

function commandsFromSplit(obs, move, aim, fire, bomb, cast) {
  var util = cast === 1 ? 1 : (bomb === 1 ? 2 : 0);
  var cmds = commandsFromHeads(obs, move, aim, fire, util);
  if (cast === 1 && bomb === 1) {
    var rest = [];
    for (var i = 0; i < cmds.length; i++) if (cmds[i].type !== "skill") rest.push(cmds[i]);
    cmds = [{ type: "skill" }, { type: "bomb" }].concat(rest);
    if (cmds.length > 16) cmds = cmds.slice(0, 16);
  }
  return cmds;
}

function argmaxMasked(arr, mask) {
  var best = -Infinity, bi = 0, saw = false;
  for (var i = 0; i < arr.length; i++) {
    if (mask && !mask[i]) continue;
    if (!isFinite(arr[i])) return -1;
    if (!saw || arr[i] > best) { best = arr[i]; bi = i; saw = true; }
  }
  return saw ? bi : 0;
}

function finiteNum(v) {
  return typeof v === "number" && Number.isFinite(v);
}

function finiteArr(a) {
  if (!a || !a.length) return false;
  for (var i = 0; i < a.length; i++) if (!finiteNum(a[i])) return false;
  return true;
}

// Every weight and bias is checked once, when the layer is first used, and
// copied into a typed array as float32 (Math.fround recovers the exact
// float32 from a shortest float32 decimal). A broken shape or a non-finite
// value makes the layer null, and a null layer makes forwardNet return null.
function prepLayer(name) {
  var w = WEIGHTS[name + ".weight"], shape = WEIGHTS[name + ".weight_shape"], b = WEIGHTS[name + ".bias"];
  if (!shape || shape.length !== 2) return null;
  var rows = shape[0], cols = shape[1];
  if (!finiteNum(rows) || !finiteNum(cols) || (rows | 0) !== rows || (cols | 0) !== cols || rows < 1 || cols < 1) return null;
  if (!w || !b || b.length !== rows || w.length !== rows * cols) return null;
  var W = new Float64Array(rows * cols), B = new Float64Array(rows);
  for (var i = 0; i < W.length; i++) {
    var v = w[i];
    if (!finiteNum(v)) return null;
    W[i] = Math.fround(v);
  }
  for (i = 0; i < rows; i++) {
    v = b[i];
    if (!finiteNum(v)) return null;
    B[i] = Math.fround(v);
  }
  return { rows: rows, cols: cols, w: W, b: B, nz: new Int32Array(cols), xv: new Float64Array(cols) };
}

var LAYER_NAMES = ["fc1", "fc2", "move", "aim", "fire", "util", "loadout", "value"];
var SPLIT_LAYER_NAMES = [
  "ability_fc1", "ability_fc2", "cast", "loadout", "value_ability",
  "move_fc1", "move_fc2", "move", "value_move",
  "shoot_fc1", "shoot_fc2", "aim", "fire", "bomb", "value_shoot"
];
var LAYERS = null;

function splitArch() {
  return typeof WEIGHTS !== "undefined" && WEIGHTS && WEIGHTS.arch === "v89";
}

function layers() {
  if (LAYERS === null) {
    var names = splitArch() ? SPLIT_LAYER_NAMES : LAYER_NAMES;
    var out = {};
    for (var i = 0; i < names.length; i++) out[names[i]] = prepLayer(names[i]);
    LAYERS = out;
  }
  return LAYERS;
}

// Inputs are mostly zero (one-hot tiles, empty slots, ReLU). Skipping them
// leaves the same terms summed in the same order, since every weight is
// finite and w * 0 adds nothing.
function linear(x, L) {
  if (!L || !x || x.length !== L.cols) return null;
  var rows = L.rows, cols = L.cols, w = L.w, b = L.b, nz = L.nz, xv = L.xv, n = 0;
  for (var j = 0; j < cols; j++) {
    var v = x[j];
    if (v !== 0) { nz[n] = j; xv[n] = v; n++; }
  }
  var y = new Array(rows);
  for (var i = 0, base = 0; i < rows; i++, base += cols) {
    var s = b[i];
    for (var t = 0; t < n; t++) s += w[base + nz[t]] * xv[t];
    // s - s is NaN for NaN and for either infinity.
    if (s - s !== 0) return null;
    y[i] = s;
  }
  return y;
}

function relu(x) {
  // `v > 0 ? v : 0` alone turns NaN and -Infinity into 0 and hides a broken trunk.
  if (!x) return null;
  var y = new Array(x.length);
  for (var i = 0; i < x.length; i++) {
    var v = x[i];
    if (v - v !== 0) return null;
    y[i] = v > 0 ? v : 0;
  }
  return y;
}

function sigmoid(z) {
  if (z - z !== 0) return z;
  if (z >= 0) {
    var e = Math.exp(-z);
    return 1 / (1 + e);
  }
  var e2 = Math.exp(z);
  return e2 / (1 + e2);
}

function forwardSplit(x, skillReady) {
  if (!finiteArr(x)) return null;
  var L = layers();
  var a1 = relu(linear(x, L.ability_fc1));
  if (!a1) return null;
  var a2 = relu(linear(a1, L.ability_fc2));
  if (!a2) return null;
  var cast = linear(a2, L.cast);
  var loadout = linear(a2, L.loadout);
  var valueA = linear(a2, L.value_ability);
  if (!cast || !loadout || !valueA || cast.length < 2) return null;
  var raw = cast[1] - cast[0];
  if (raw - raw !== 0) return null;
  var ready = (skillReady === undefined || skillReady === null) ? 1 : +skillReady;
  var gate = (ready > 0.5 && sigmoid(raw) > 0.5) ? 1 : 0;
  var body = x.concat([gate, raw]);
  var m1 = relu(linear(body, L.move_fc1));
  if (!m1) return null;
  var m2 = relu(linear(m1, L.move_fc2));
  if (!m2) return null;
  var s1 = relu(linear(body, L.shoot_fc1));
  if (!s1) return null;
  var s2 = relu(linear(s1, L.shoot_fc2));
  if (!s2) return null;
  var move = linear(m2, L.move);
  var aim = linear(s2, L.aim);
  var fire = linear(s2, L.fire);
  var bomb = linear(s2, L.bomb);
  var valueM = linear(m2, L.value_move);
  var valueS = linear(s2, L.value_shoot);
  if (!move || !aim || !fire || !bomb || !valueM || !valueS) return null;
  return {
    move: move,
    aim: aim,
    fire: fire,
    bomb: bomb,
    cast: cast,
    loadout: loadout,
    value_move: valueM[0],
    value_shoot: valueS[0],
    value_ability: valueA[0],
    gate: gate,
    raw_logit: raw,
    fc1: a1,
    fc2: a2
  };
}

function forwardNet(x, skillReady) {
  if (splitArch()) return forwardSplit(x, skillReady);
  if (!finiteArr(x)) return null;
  var L = layers();
  var h1 = relu(linear(x, L.fc1));
  if (!h1) return null;
  var h2 = relu(linear(h1, L.fc2));
  if (!h2) return null;
  var move = linear(h2, L.move), aim = linear(h2, L.aim), fire = linear(h2, L.fire);
  var util = linear(h2, L.util), loadout = linear(h2, L.loadout), valueV = linear(h2, L.value);
  if (!move || !aim || !fire || !util || !loadout || !valueV) return null;
  return {
    move: move,
    aim: aim,
    fire: fire,
    util: util,
    loadout: loadout,
    value: valueV[0],
    fc1: h1,
    fc2: h2
  };
}

var mapCache = null;

function act(o) {
  try {
    if (!o || typeof o !== "object" || !o.me) return { commands: [{ type: "wait" }], speech: [] };
    if (o.map) mapCache = o.map;
    var obs = o;
    if (!obs.map && mapCache) {
      obs = {};
      for (var k in o) obs[k] = o[k];
      obs.map = mapCache;
    }
    var feat = encodeObs(obs);
    if (!finiteArr(feat)) return { commands: [{ type: "wait" }], speech: [] };
    if (splitArch()) return actSplit(obs, o, feat);
    var logits = forwardNet(feat);
    if (!logits || !finiteArr(logits.fc1) || !finiteArr(logits.fc2) || !finiteArr(logits.move) || !finiteArr(logits.aim) || !finiteArr(logits.fire) || !finiteArr(logits.util) || !finiteArr(logits.loadout) || !finiteNum(logits.value)) {
      return { commands: [{ type: "wait" }], speech: [] };
    }
    var mask = legalMasks(obs);
    var move = argmaxMasked(logits.move, mask.move);
    var aim = argmaxMasked(logits.aim, mask.aim);
    if (move < 0 || aim < 0) return { commands: [{ type: "wait" }], speech: [] };
    var fireMask = guardOn() ? guardedFire(obs, move, aim, mask.fire) : mask.fire;
    var fire = argmaxMasked(logits.fire, fireMask);
    var util = argmaxMasked(logits.util, mask.util);
    if (move < 0 || aim < 0 || fire < 0 || util < 0) return { commands: [{ type: "wait" }], speech: [] };
    var commands = commandsFromHeads(obs, move, aim, fire, util);
    if (!commands.length) commands = [{ type: "wait" }];
    var out = { commands: commands, speech: [] };
    if (o.first) out.loadout = String(LOADOUT || "shield").slice(0, 16);
    return out;
  } catch (e) {
    return { commands: [{ type: "wait" }], speech: [] };
  }
}

function actSplit(obs, o, feat) {
  var ready = (+obs.me.skillCd || 0) <= 0 ? 1 : 0;
  var logits = forwardNet(feat, ready);
  if (!logits || !finiteArr(logits.move) || !finiteArr(logits.aim) || !finiteArr(logits.fire) || !finiteArr(logits.bomb) || !finiteArr(logits.cast) || !finiteArr(logits.loadout) || !finiteNum(logits.value_move) || !finiteNum(logits.value_shoot) || !finiteNum(logits.value_ability) || !finiteNum(logits.gate) || !finiteNum(logits.raw_logit)) {
    return { commands: [{ type: "wait" }], speech: [] };
  }
  var mask = legalMasks(obs);
  var cast = argmaxMasked(logits.cast, mask.cast);
  var move = argmaxMasked(logits.move, mask.move);
  var aim = argmaxMasked(logits.aim, mask.aim);
  if (move < 0 || aim < 0 || cast < 0) return { commands: [{ type: "wait" }], speech: [] };
  var fireMask = guardOn() ? guardedFire(obs, move, aim, mask.fire) : mask.fire;
  var fire = argmaxMasked(logits.fire, fireMask);
  var bomb = argmaxMasked(logits.bomb, mask.bomb);
  if (fire < 0 || bomb < 0) return { commands: [{ type: "wait" }], speech: [] };
  var commands = commandsFromSplit(obs, move, aim, fire, bomb, cast);
  if (!commands.length) commands = [{ type: "wait" }];
  var out = { commands: commands, speech: [] };
  if (o.first) out.loadout = String(LOADOUT || "shield").slice(0, 16);
  return out;
}
