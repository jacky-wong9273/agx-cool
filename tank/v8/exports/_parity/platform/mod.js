// tank v8 decision net — inline weights, no runtime fetch.
// Non-finite hidden or logit, a broken layer shape, or a throw → {commands:[{type:'wait'}]}.
// No rule-policy fallback. FIRE_GUARD masks fire that is a steel dud or can bounce back.
const LOADOUT = "shield";
const FIRE_GUARD = false;
const ENGINE = "platform";
const WEIGHTS = {"fc1.weight": [-0.012744585,0.013086555,0.013358902,-0.027761498,-0.010999134,-0.06589932,0.020315988,-0.051474888,0.032610126,-0.10538864,-0.013838897,-0.060587157,0.049206108,-0.046081804,0.08715346,0.06152101,0.029667791,-0.04831738,0.089102924,-0.14691004,-0.061526448,0.114734,-0.007161195,0.020330895,0.028130908,-0.030565761,0.101549186,-0.032092266,0.18329993,0.091769114,-0.025783435,0.011767777,-0.046516333,-0.090570845,0.0658038,0.021657264,0.06257411,0.045314033,-0.007038741,0.17618702,-0.012353761,0.07191057,-0.047438625,0.039942615,0.037585348,-0.0028410838,-0.05580595,0.044338845,0.098168574,0.08969597,-0.08059714,0.09906112,0.123176545,-0.027753519,-0.101586044,-0.0846548,-0.006576784,0.012412154,-0.022630932,0.08422875,-0.0686973,0.022138342,-0.044319626,-0.08694127,-0.03233743,0.16842403,0.06953479,0.17899148,0.026206013,0.019618247,-0.007480673,0.10502584,0.07635241,-0.027427303,-0.13736649,-0.04429654,0.0042098076,-0.16904126,-0.009934466,0.034164246,-0.034650404,0.06974913,-0.08305174,-0.08090125,0.0127756465,0.055372268,-0.0019090829,0.07569957,0.05751829,-0.0027053317,-0.06920652,-0.0067779315,0.028546046,-0.015612515,0.08283248,0.012590134,0.005405408,0.05462992,0.11810191,0.009294774,0.12788303,-0.00855044,-0.08627607,-0.07993528,-0.060487002,-0.012256884,-0.031193927,0.12309904,-0.16989923,0.031143324,-0.1014063,-0.10619837,-0.09959601,0.114371166,0.01067066,-0.010932478,0.048698258,-0.0044800765,0.09111619,0.054921508,-0.012775321,0.03372707,-0.15916514,0.07128466,-0.045528118,-0.032782577,-0.050191633,0.03631792,-0.0050688344,0.10520526,0.048863854,0.15256834,0.047764756,-0.04174704,-0.07390897,0.049676634,-0.020377953,-0.115407124,0.014055184,0.008408515,0.008615134,-0.0018521176,-0.030577544,0.0991948,0.08662244,-0.0602949,0.0036842953,-0.21092834,-0.053990755,-0.041905064,-0.033863094,0.053519797,0.0055188336,-0.023641054,0.0171076,-0.007864823,-0.03964218,0.1926919,0.085895374,-0.06336084,0.044181574,-0.11274422,-0.06216125,0.011149456,0.004800761,-0.0144151915,0.025549749,-0.06302945,-0.07033568,-0.047299005,0.14191736,-0.1674506,0.093158856,-0.083772175,0.02393531,-0.079420604,-0.095372654,-0.08786707,-0.009482572,-0.021036433,-0.11462363,-0.04244398,0.055684615,0.085195094,0.038513336,-0.12459417,0.020160208,-0.03939733,0.08633026,0.061759014,0.034354568,-0.14876045,-0.014879294,0.09666769,0.037498448,-0.12626061,0.008913378,-0.07270324,-0.05745791,0.031124676,-0.013604753,-0.014959201,-0.10763896,0.012091235,-0.00694347,-0.15800916,-0.12270145,-0.10545792,-0.14195737,-0.031169752,-0.11627704,-0.014349146,-0.07649734,0.071348995,-0.1398524,-0.015163255,-0.076985024,0.16130894,-0.05210052,0.009990492,-7.137352e-05,-0.19221967,0.03951831,-0.00628388,0.09243963,-0.027235502,-0.020773226,0.104711264,0.016780764,-0.026391791,-0.13328108,0.0397772,0.08033665,-0.09046022,0.1365667,0.009815631,0.04459752,0.00069533114,-0.038566127,0.09346443,0.048424806,0.13239883,0.072635494,-0.07500964,0.0762936,-0.009706694,0.046437226,0.042831633,0.04236174,-0.17189424,-0.11764517,0.12660418,-0.03116853,-0.0055498094,0.03587773,0.14189091,0.015059784,-0.05067939,0.055457346,-0.031357367,0.020773597,-0.12285554,0.03513,-0.097175635,0.05977366,-0.056314815,-0.035907846,0.07224774,-0.07314069,0.1091013,0.009695655,0.022317495,-0.07438368,0.13509995,0.018837504,0.030984104,-0.0577582,-0.15658921,-0.008389061,-0.10017396,-0.05531266,-0.05339747,-0.09370425,-0.040502448,0.032758076,0.094128124,-0.040211733,-0.13767616,0.020141726,-0.019655988,-0.16411544,-0.037830025,-0.038691636,0.047125865,0.07514729,-0.029732803,0.04027893,-0.07955999,-0.011358892,0.015404159,0.073875606,0.11238288,0.07397099,0.16257215,-0.0027200517,0.061127447,0.027367828,-0.040603705,0.023886913,0.049945004,-0.09504161,0.08200051,-0.0481308,-0.070332594,0.08997721,0.012746174,0.073552705,-0.058089323,-0.11785934,-0.01960252,-0.087501556,0.033398896,-0.122481495,0.07723018,-0.03326952,0.13434167,-0.038846426,-0.03994992,0.006026574,0.098837934,-0.02907638,0.051254693,-0.014479484,0.02003153,0.08361768,0.01245793,0.22920555,-0.07471386,0.06506772,0.037268735,0.117072284,0.07607406,0.103019066,0.060973722,0.08856268,-0.06711436,0.10599685,0.107038274,0.023341278,-0.020434085,0.025501972,0.12442845,-0.079887256,-0.016449224,0.03438877,0.084819175,-0.10622212,-0.111193165,0.06463936,0.057727292,0.010471621,-0.07075173,0.03355647,0.029832296,-0.017692458,-0.09008074,-0.13407248,-0.09388871,0.16059136,0.11103001,0.1344898,-0.023670642,-0.04570388,0.21528256,0.07926955,0.03055022,-0.009520069,-0.0870316,0.095721066,-0.02098466,-0.040251996,-0.031184448,-0.016942643,-0.054093108,0.03850471,-0.04657885,-0.07642093,0.078638434,-0.14149812,0.01658458,0.0006147181,0.1421019,-0.19626237,0.025123011,0.05685949,-0.040596697,0.052804265,0.11555304,-0.040781382,0.083222635,-0.09793468,-0.043651257,0.05279209,0.017489836,0.06473094,-0.043754783,0.01497397,0.016324092,0.00056552136,0.094905965,0.0120373815,-0.089344524,0.12010197,0.007367782,-0.13097413,0.015782319,0.08230384,-0.15517649,0.0144895995,0.085234165,-0.033628076,0.038361315,0.06758196,0.12228639,0.09186349,0.15852317,0.084088236,-0.06477203,-0.16310236,-0.050813537,0.08273571,0.105073825,0.10017343,0.013866604,0.028331019,-0.070580006,-0.1276339,0.12883835,0.055059,0.027105102,-0.010467728,-0.012220348,-0.10470327,0.008069208,0.12079034,-0.10701555,0.00092658453,0.06404385,-0.009202673,0.097319946,-0.030358125,0.05246824,-0.1253127,0.055313174,-0.06435889,0.094488285,0.006426891,0.060607042,0.05572365,-0.10479185,-0.12856798,0.012372061,0.107517876,0.06887641,-0.051774755,0.087140426,0.13261282,-0.02896667,-0.014963968,-0.12926905,0.054158334,-0.018480737,-0.15867276,-0.016239138,0.045118183,-0.005566688,-0.14386068,-0.012115532,0.045916427,-0.033304017,-0.055030327,-0.015761374,0.07016467,-0.00090792787,0.0008810005,-0.061697204,0.078197785,0.12090467,0.0869401,-0.057938937,0.044101477,0.076584466,0.11200752,0.12527435,0.045421995,0.07691884,-0.15087727,-0.094078675,0.10849997,-0.012470838,0.0022781254,0.016169077,-0.09710937,-0.06633678,0.049379826,-0.07267704,-0.02057261,-0.12941639,-0.0012245238,0.059490994,-0.018536353,0.053487435,-0.06899405,0.12929006,0.034419227,-0.032272097,-0.056572534,-0.02552745,0.13158739,-0.111428715,0.10070713,0.082345426,-0.047633566,-0.0685674,-0.0016798553,0.04391406,0.027151393,0.037066348,-0.055137902,-0.008511878,0.016271597,0.14040722,-0.01297021,0.037497967,0.107093886,0.027677912,0.03294184,0.053802818,-0.060536917,-0.038245592,0.025830943,-0.070450455,-0.09729069,0.0043823547,0.06495774,-0.048979755,-0.015765056,-0.010241737,0.04029464,0.09148299,-0.0196424,0.117000766,0.08549889,-0.008457954,0.11538533,-0.03290493,-0.045679756,0.032885958,-0.030483197,-0.054950044,0.062498063,0.0019418242,-0.06499342,-0.13999261,0.07913857,0.008929675,0.056364648,-0.023597075,0.06993908,0.01836778,0.030258674,-0.05461938,-0.043695744,-0.10311709,-0.03622181,0.11821623,-0.16257629,0.009805596,0.04356559,-0.040019307,0.03460069,-0.045133863,0.06995444,0.012390576,0.043732036,0.08763264,0.061525416,-0.14550325,-0.09669241,0.017646298,-0.03211251,-0.0814941,-0.080092795,-0.029616328,-0.18069085,0.01717976,-0.11295833,-0.12248214,-0.12189161,-0.04608319,0.031494603,-0.053143602,-0.0031518138,0.13249442,-0.07423473,0.0061124833,-0.045645855,0.11059729,0.090532154,0.10222415,0.028227434,-0.086775616,-0.065971166,0.00612272,-0.05184159,-0.16661586,-0.025756774,0.09314071,0.08021314,0.09964366,0.03308935,0.04975645,-0.07140963,-0.16606766,0.05982584,0.025538364,-0.018395072,0.015910348,0.028510282,0.028658241,-0.032058347,0.0658965,0.03125979,-0.032308772,-0.11867426,0.01750691,-0.02238113,-0.0072077587,-0.09515559,0.13530724,-0.038575605,-0.10543473,-0.01721904,-0.06174838,0.024349473,0.000107625274,0.011728362,0.053922135,-0.121518016,-0.10917837,-0.07618111,-0.07347852,0.008629541,-0.06794241,-0.044097792,0.096091904,-0.09581987,-0.071714014,0.07930984,0.15272017,-0.12944266,0.18692252,-0.056214627,0.06368483,0.065200895,0.01233493,-0.03102032,0.04818329,0.00019114515,0.058653876,-0.08962375,0.100189306,0.03690312,0.11059972,0.007018076,-0.11280131,0.04950904,-0.08197251,0.0020672483,-0.008239399,0.029510925,-0.116096266,0.06792221,0.10368474,0.07424971,0.014950462,0.007304211,0.0216293,0.067314155,-0.11153952,0.010720344,0.047474857,-0.030686805,0.002217744,0.09597062,-0.0589694,0.02174287,0.056313943,-0.12777957,-0.049412835,0.09416302,0.068427265,-0.0687094,0.03259097,0.10245242,-0.06674633,0.07055247,-0.031109598,0.121992655,-0.04062774,-0.0401012,-0.15329885,-0.09193537,-0.054105528,-0.06760283,-0.08383884,0.006506704,0.08873516,0.060426727,0.034307417,0.03568683,-0.14897135,-0.014683575,0.0028787765,-0.016594922,-0.06159398,0.09039156,-0.043113086,0.162811,0.042329542,0.15562773,-0.026696343,-0.061454844,0.032437503,0.08174252,-0.025554415,0.053321455,-0.04239678,-0.055047203,-0.03488755,0.16923647,-0.018746356,0.0059693013,0.10539644,-0.07880315,-0.046140585,0.124131285,-0.022009809,-0.0024994572,-0.048648585,0.041934326,0.014905656,-0.012825941,0.030343559,-0.0437315,-0.024647266,0.04374204,-0.04388855,0.026916552,-0.06283872,0.10675106,0.033325393,-0.11106757,-0.017076507,0.021752726,0.09838821,0.02381156,0.020448733,-0.12859,0.0035856662,0.06958777,0.034547724,0.00438895,-0.107587345,0.084711455,-0.025534365,0.056217436,0.12801915,0.024923159,0.12776196,-0.053834368,0.014269205,-0.031620827,0.029728506,0.009377375,-0.00088853994,0.04013412,-0.0013828239,0.0095003545,-0.023535278,-0.032868948,-0.029776623,0.059124667,0.0035833833,-0.07808148,-0.003209716,-0.078954026,-0.04119209,0.062610425,0.12457877,-0.101805136,-0.17051105,-0.0038399228,0.16771603,0.0116403,-0.10038733,-0.16261819,-0.050433565,-0.013317306,0.06775613,-0.10280426,-0.027444279,0.11783443,-0.026434569,0.0941658,-0.10085553,-0.12214319,0.03344085,0.01646125,0.14415078,-0.028324313,-0.119638145,-0.031700905,0.017306117,-0.012975131,-0.05286801,0.050612587,-0.19685541,-0.07284365,0.026982948,0.017620284,-0.07239225,-0.089410156,-0.08434357,-0.027078504,0.050497375,0.055672247,-0.115531266,0.05289925,0.030884769,-0.05055553,0.039429203,-0.034808163,-0.029082045,-0.033399552,0.096996196,-0.14363529,-0.057646986,0.0071506402,-0.03993208,0.073743545,-0.033957694,-0.062934995,0.10189179,0.041602843,0.00625409,-0.1316559,-0.070378736,-0.06292338,-0.05508048,0.020755595,-0.05537632,-0.08994587,-0.0067254845,-0.08727687,-0.004183461,-0.05021744,-0.0057245903,-0.11757234,0.08101727,-0.08758393,0.12761244,-0.015404011,-0.043449115,-0.03648443,-0.12779145,0.048233688,0.015467025,-0.05320271,-0.031089762,0.042897716,-0.09074529,0.049963586,-0.15412001,-0.07330271,-0.08120226,0.016191628,-0.08067429,0.109847516,-0.1088387,0.07269184,-0.10189415,-0.08731921,0.01586605,0.062133264,0.0022104455,0.06793967,0.07860473,-0.05225019,-0.013602237,0.122661166,-0.027573679,0.05721192,-0.1751316,0.005027341,0.098792575,-0.061489597,-0.10443678,0.17168471,-0.08670657,0.069154106,0.037009384,-0.024406835,0.051372763,-0.030562673,-0.006441171,-0.089774646,0.10278551,-0.086746596,-0.012700477,-0.05368435,-0.008175466,-0.064497426,0.15132862,-0.056705095,0.053411737,-0.22377704,0.019871978,-0.008698447,0.10838476,-0.036219243,0.035719164,-0.12099578,-0.017908,-0.08025077,-0.07110125,-0.004789998,0.008479742,-0.003994827,0.18294127,-0.011264273,-0.08026514,-0.00013434186,-0.12723316,-0.053170316,-0.016773377,-0.095294744,0.0374022,0.06576874,-0.09066647,0.033902448,0.030426571,0.17833774,0.0054209153,-0.12726544,-0.06373903,0.027284676,-0.09283008,-0.050540294,-0.038081188,-0.12747043,0.0076436154,-0.07480608,-0.018212816,0.13051026,-0.055780347,-0.06732466,0.06648855,0.10768832,-0.14936116,0.12707905,-0.026346931,-0.051498745,0.0538213,0.027758405,0.10037909,0.03885776,0.07148842,-0.024541667,-0.010622007,0.0051798653,0.008048799,-0.002131701,-0.033919994,-0.036445864,-0.012967559,0.012704417,-0.007448812,-0.05666461,0.022965211,0.028118765,0.12180448,-0.010060556,0.05827036,0.0071452325,-0.032462876,0.08442476,-0.08095474,-0.04484004,0.014893373,-0.030661685,-0.036007307,0.04913364,-0.09906014,-0.017024461,-0.015212117,0.014604396,0.09121495,0.08700506,-0.09413927,-0.016578779,0.09709442,0.0023908261,-0.037410118,-0.056621514,0.12797831,0.08513957,0.035518955,-0.055816554,-0.07859091,-0.092192814,-0.0244392,-0.028237518,-0.015549706,-0.16144393,0.042934075,0.046233192,-0.036402028,0.076635644,-0.015508281,0.113049,0.08530073,-0.042485926,-0.03507731,0.1697611,0.010721878,0.04376348,-0.028774928,-0.076365545,-0.021673286,0.025323285,0.09634894,-0.09407966,0.02229072,-0.055514865,-0.102302134,0.074063994,0.025184944,0.047578815,-0.066157155,-0.06692979,-0.027640827,0.02874071,0.00427632,0.022162396,0.06585245,0.048952274,-0.057059057,0.0525548,-0.039200902,0.011054912,-0.036455285,0.057366647,-0.0043996475,-0.04882519,-0.019920582,-0.01916473,0.059591934,0.05445927,-0.1490215,-0.07355325,-0.052080274,0.07857713,0.031698175,-0.11122531,0.077133894,-0.13179061,0.11739843,-0.034862068,0.02712604,-0.07877945,0.07891247,-0.13990289,-0.08409431,-0.005695653,-0.08135341,0.0435042,-0.056704406,-0.044740453,-0.0532911,0.04271981,-0.020848276,-0.1706721,0.09009814,0.14144747,0.08331756,-0.044413064,-0.031302076,-0.019252548,0.0054849093,0.04992713,0.08563588,-0.12865135,-0.050249204,-0.008147713,0.088671155,0.052612334,0.1457397,-0.11079912,0.111314364,-0.08914089,0.09251948,0.082336515,0.08096509,0.097420946,0.1711522,-0.004724673,0.0029657616,-0.10490216,0.017809372,0.02012243,0.03806163,-0.029464327,-0.09850563,0.048455693,0.059583362,0.0908228,-0.058813635,0.11062975,0.23682916,0.1642359,-0.13389301,0.1362619,-0.036555465,-0.042234134,0.087831855,-0.11989789,0.054274023,-0.12674282,-0.05698449,0.049512103,-0.09087954,0.11648093,-0.11465797,0.00010381347,-0.027792132,-0.07437261,0.0060173366,0.11026814,0.045462213,-0.12694758,-0.030808145,-0.06873091,-0.009847326,-0.05801176,-0.062874965,0.028838214,-0.05268679,-0.069376014,0.040351056,-0.09856622,0.09045238,-0.020683633,-0.050189674,-0.031084217,-0.038376033,0.016409522,-0.09655153,-0.175616,0.12070441,0.11654789,0.021841904,-0.09592218,-0.08844343,-0.04232369,-0.1048739,0.089167684,-0.015223121,-0.045446116,-0.112666905,-0.03397172,0.055831116,-0.09236618,0.0652641,0.07522255,0.08593596,0.019599697,0.021350466,0.03611107,0.0029619732,0.12305288,-0.0206934,0.044532467,0.01708449,-0.028096963,-0.08912611,-0.07253381,0.053273734,0.0735722,-0.03254757,0.07008787,-0.1048365,0.028247345,0.04507002,0.012543735,-0.021958059,0.03265596,0.04249938,-0.09999112,-0.032507394,0.06943408,0.031547215,0.07632105,0.032925487,0.016550036,-0.1503554,0.082767166,0.0064286455,0.16834898,0.0042797495,-0.13866366,-0.021527385,-0.02782745,-0.18915786,0.03275837,0.03537446,0.13444984,0.057275012,0.040726393,-0.0069963,0.12641926,0.069271244,0.032155927,-0.08971387,0.106245294,0.12524523,-0.12072019,-0.04075717,-0.1217774,-0.014645109,-0.06783991,0.10659498,0.026639491,-0.0009705927,-0.00937615,-0.029462028,0.10444793,0.03494945,-0.021430045,-0.120645806,-0.025935214,-0.07961777,0.04961174,0.07558005,0.050269455,0.02119965,0.011652948,-0.07806723,-0.024550974,-0.13117258,0.09779025,-0.052184526,-0.05476844,-0.0024013498,-0.0110897655,0.11603902,-0.022442494,-0.02741632,0.032180015,-0.006822973,0.06342881,-0.0874104,0.0539006,-0.098560326,0.03793366,-0.06374827,0.013315521,0.07211091,-0.061458837,0.06558221,-0.06920314,0.08971766,0.008422121,-0.0065059303,0.13585807,0.14263454,-0.024808913,-0.0827405,0.077881694,-0.12563731,-0.09738137,-0.039044414,0.029017227,-0.119301036,0.16699342,-0.031510793,0.061190963,-0.051359247,-0.07276569,0.04222099,0.0854039,0.010009471,-0.16415694,0.05258288,0.0014527402,-0.03941723,-0.04709435,-0.13782722,-0.0053911754,-0.145595,-0.039676268,-0.068472415,0.0062401267,-0.09462795,-0.122909434,-0.08988416,-0.030404292,0.061810017,-0.06118008,0.10376904,-0.010028171,-0.10937455,-0.06738996,0.07926259,0.033971902,0.19729525,-0.17057441,-0.018457605,-0.034545846,0.028718999,0.07411347,0.11869304,0.094334036,0.0771957,-0.031364102,-0.1702753,0.10470364,-0.079196565,-0.028407063,-0.004593723,-0.05541934,0.04893651,-0.0715398,-0.0105179455,-0.072953574,-0.024116237,-0.0021151223,-0.041599452,-0.009726937,-0.085048124,-0.14132363,0.003708857,0.03171152,-0.056983728,-0.06536051,0.014783022,0.057835106,0.080052346,0.051615227,-0.08985497,-0.12967622,0.1585123,0.104333095,0.019181984,0.01842651,0.0056530186,0.04503883,-0.026230847,0.03490039,-0.026201617,-0.09867523,0.028957583,-0.104238875,-0.14888793,-0.04047516,-0.093085505,-0.12624006,0.072962634,-0.06814408,0.010940167,-0.09239232,0.0069052465,0.1074352,0.03126009,-0.11353343,-0.087525524,-0.066822425,-0.117223784,-0.08882699,0.10384347,0.031017581,-0.049463056], "fc1.weight_shape": [4, 348], "fc1.bias": [0,0,0,0], "fc1.bias_shape": [4], "fc2.weight": [0.50957185,-0.32216477,0.73047215,-0.65377665,0.05619431,0.16634196,0.47653118,0.24610136,0.761367,0.37454045,-0.2043233,0.13900732,0.83302367,-0.3617381,0.33607486,-0.7130332], "fc2.weight_shape": [4, 4], "fc2.bias": [0,0,0,0], "fc2.bias_shape": [4], "move.weight": [0.0016612854,-0.0039568082,0.013964475,-0.016433174,0.0070821247,0.0026836002,-0.008288975,-0.008179386,-0.0067155217,-0.031409115,-0.005980717,-0.009789118,-0.0006401322,-0.0077781817,-0.004476656,-0.0022891406,0.0036491312,0.0133943865,-0.01330494,0.0015456664], "move.weight_shape": [5, 4], "move.bias": [0,0,0,0,0], "move.bias_shape": [5], "aim.weight": [-0.0025948093,-0.010504,-0.008249851,-0.0107507855,0.017166974,0.008069696,-0.012781184,-0.0018664149,-0.01889581,-6.745881e-07,0.011911401,-0.0042071883,0.002090439,-0.0008343716,-0.0006846913,0.012116492,0.0097063305,0.0038342185,-0.002158653,0.0032701371,-0.014668156,0.013492346,-0.0035458957,-0.015020183,-0.0045092627,-0.011186801,0.019073766,0.0019443686,-0.004878387,-0.016114183,-0.005930542,-0.0024854161], "aim.weight_shape": [8, 4], "aim.bias": [0,0,0,0,0,0,0,0], "aim.bias_shape": [8], "fire.weight": [0.013214165,-0.0012973275,-0.0077196714,-0.005727889,-0.011217372,0.004231916,0.00040830544,-0.0029098913], "fire.weight_shape": [2, 4], "fire.bias": [0,0], "fire.bias_shape": [2], "util.weight": [0.015361884,0.012193804,0.0070762266,0.007559714,0.012127751,0.005121636,-0.023410168,-0.005123784,0.00038423206,0.005142507,0.00014382236,0.012616267], "util.weight_shape": [3, 4], "util.bias": [0,0,0], "util.bias_shape": [3], "loadout.weight": [0.016787432,0.00700291,-0.0037804067,-0.018233653,-0.009995462,0.0015387384,0.009650805,-0.00091236015,-0.010146784,0.025208652,-0.009697841,-0.022952573,0.007874784,-0.010522457,-0.01551516,0.019237062], "loadout.weight_shape": [4, 4], "loadout.bias": [0,0,0,0], "loadout.bias_shape": [4], "value.weight": [-0.01414682,-0.0060269996,-0.017295728,-0.005181067], "value.weight_shape": [1, 4], "value.bias": [0], "value.bias_shape": [1]};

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
var V811_LAYER_NAMES = [
  "enc_fc1", "enc_fc2",
  "ability_fc1", "ability_fc2", "cast", "loadout", "value_ability",
  "move_fc1", "move_fc2", "move", "value_move",
  "shoot_fc1", "shoot_fc2", "aim", "fire", "bomb", "value_shoot"
];
var LAYERS = null;

function splitArch() {
  return typeof WEIGHTS !== "undefined" && WEIGHTS && WEIGHTS.arch === "v89";
}

function parallelArch() {
  return typeof WEIGHTS !== "undefined" && WEIGHTS && WEIGHTS.arch === "v811";
}

function layers() {
  if (LAYERS === null) {
    var names = parallelArch() ? V811_LAYER_NAMES : (splitArch() ? SPLIT_LAYER_NAMES : LAYER_NAMES);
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

function effectOn(me) {
  var ef = (me && me.effects) || {};
  if ((+ef.shield || 0) > 0 || (+ef.cloak || 0) > 0 || (+ef.boost || 0) > 0 || (+ef.pierce || 0) > 0) return 1;
  if (me && me.pierce) return 1;
  return 0;
}

function zeros(n) {
  var y = new Array(n);
  for (var i = 0; i < n; i++) y[i] = 0;
  return y;
}

function forwardParallel(x, skillReady, abilityOn) {
  if (!finiteArr(x)) return null;
  var L = layers();
  var e1 = relu(linear(x, L.enc_fc1));
  if (!e1) return null;
  var e2 = relu(linear(e1, L.enc_fc2));
  if (!e2) return null;
  var on = (abilityOn === undefined || abilityOn === null) ? 0 : +abilityOn;
  if (on - on !== 0) return null;
  var body = e2.concat([on]);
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
  var ready = (skillReady === undefined || skillReady === null) ? 1 : +skillReady;
  var cast, loadout, valueA;
  if (!(ready > 0.5)) {
    cast = zeros(L.cast.rows);
    loadout = zeros(L.loadout.rows);
    valueA = [0];
  } else {
    var a1 = relu(linear(e2, L.ability_fc1));
    if (!a1) return null;
    var a2 = relu(linear(a1, L.ability_fc2));
    if (!a2) return null;
    cast = linear(a2, L.cast);
    loadout = linear(a2, L.loadout);
    valueA = linear(a2, L.value_ability);
    if (!cast || !loadout || !valueA) return null;
  }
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
    ability_on: on,
    fc1: e1,
    fc2: e2
  };
}

function forwardNet(x, skillReady) {
  if (parallelArch()) return forwardParallel(x, skillReady, 0);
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
    if (parallelArch()) return actParallel(obs, o, feat);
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

function actParallel(obs, o, feat) {
  var me = obs.me || {};
  var ready = (+me.skillCd || 0) <= 0 ? 1 : 0;
  var on = effectOn(me);
  var logits = forwardParallel(feat, ready, on);
  if (!logits || !finiteArr(logits.move) || !finiteArr(logits.aim) || !finiteArr(logits.fire) || !finiteArr(logits.bomb) || !finiteArr(logits.cast) || !finiteNum(logits.value_move) || !finiteNum(logits.value_shoot) || !finiteNum(logits.value_ability) || !finiteNum(logits.ability_on)) {
    return { commands: [{ type: "wait" }], speech: [] };
  }
  var mask = legalMasks(obs);
  var cast;
  if (me.skill === "repair" && (+me.hp || 0) < 3 && ready > 0.5) {
    cast = 1;
  } else if (!(ready > 0.5)) {
    cast = 0;
  } else {
    cast = argmaxMasked(logits.cast, mask.cast);
  }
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
