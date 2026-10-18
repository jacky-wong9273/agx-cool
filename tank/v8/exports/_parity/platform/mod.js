// tank v8 decision net — inline weights, no runtime fetch.
// Non-finite hidden or logit, a broken layer shape, or a throw → {commands:[{type:'wait'}]}.
// No rule-policy fallback. FIRE_GUARD masks fire that is a steel dud or can bounce back.
const LOADOUT = "shield";
const FIRE_GUARD = false;
const ENGINE = "platform";
const WEIGHTS = {"fc1.weight": [-0.013041978,0.00073371036,-0.038112212,0.11514195,0.057444762,0.024150576,-0.16560459,0.12834473,-0.12846889,-0.010922281,-0.055645317,-0.009412626,-0.0062330137,0.031187033,0.036415283,-0.022949351,-0.02843077,-0.20162496,-0.044986937,0.092521094,-0.014273124,-0.05364711,-0.047839914,-0.014218247,0.034477167,-0.0016289436,-0.02345518,0.035532504,-0.13175716,0.09935113,-0.050495293,0.06966291,-0.102346934,-0.020516368,0.08187422,-0.04160945,-0.09754562,0.100488156,0.046105307,-0.005721798,-0.05680437,-0.005868444,-0.023501113,0.05873551,0.07798309,0.024908729,-0.042219456,-0.0675935,0.0018450454,-0.070651665,-0.04602705,0.013465477,0.08113652,0.11318029,0.00585188,0.030676898,-0.023858432,-0.0853004,-0.07830297,0.013452647,-0.12327328,0.026816593,-0.07577031,-0.083827615,-0.0014980449,-0.1807704,0.009578488,-0.005070722,-0.059185293,-0.15754086,-0.07953493,0.040272586,0.15589301,0.00065418717,0.08785854,-0.14608613,-0.04144592,-0.034144603,0.18429449,0.060217597,-0.044144746,-0.062359635,-0.10885435,0.024030842,0.07305411,-0.10073825,0.0007876938,0.06842423,0.045999385,-0.036543045,-0.049024392,-0.10582942,-0.18055435,0.122762635,0.027151896,0.002042563,0.07778114,0.081822485,0.032912128,0.025318613,-0.036677726,0.10957,-0.05064514,0.012599169,0.0907694,-0.011748091,0.20159043,0.023086691,-0.10247285,0.0129834935,-0.18824063,0.007301746,-0.20076531,-0.08601155,0.043388776,0.0054586446,0.04592732,0.033166796,-0.10738659,-0.096562594,0.05785261,0.0053508985,-0.082393184,-0.06649353,0.017328922,0.067256354,-0.021493142,0.0030927386,-0.062299233,0.014882703,-0.04763558,0.08179434,-0.010800726,0.025117856,0.050069936,0.061137173,0.075286776,-0.0027805967,-0.00075977494,0.09171367,0.08082176,0.16570054,0.06088364,0.17824091,0.023068188,-0.037652146,0.12049341,-0.10504042,-0.12808064,-0.008573738,-0.07038165,0.06887908,0.01371846,0.03613708,-0.031278923,0.10523473,0.123213336,-0.072291754,0.14321268,0.054903883,-0.07875437,0.11255545,0.009007332,-0.07445267,-0.046694815,0.012326874,-0.04578321,0.05976118,0.045662314,-0.06920078,-0.038401403,0.099639915,-0.16169594,0.066721186,0.03631286,-0.14232928,-0.05666142,0.12558411,-0.0016689847,-0.10515049,-0.15999357,-0.09855323,0.072673194,0.014729819,-0.039260257,-0.13529338,-0.022047525,0.17885607,0.10194357,-0.016656268,0.096815005,-0.05948986,0.035089713,-0.15102585,-0.042131826,-0.0017181291,0.04326325,0.051370785,-0.034957007,-0.088484995,-0.038239956,-0.11349616,-0.101572536,0.09861174,0.087298445,0.03474624,-0.075653486,-0.25821438,-0.033498563,0.033674873,-0.14525092,0.02075023,0.13417676,0.116531745,-0.053610373,-0.056540437,0.044535972,0.059985083,-0.14405017,0.012588332,0.009376165,-0.018642368,-0.09513924,-0.006919367,-0.053903006,0.08377605,0.009584808,-0.11075258,0.07139364,-0.018583672,0.02321576,0.011678705,-0.07332457,-0.042984392,0.05244465,0.10123617,0.005863519,-0.01073789,0.08832255,-0.061892815,-0.038586736,0.022889653,0.06927982,0.018070314,0.0072352197,-0.03315,-0.007584293,0.05076588,-0.05311879,-0.11153414,-0.046186253,-0.008067213,0.091051236,0.02332788,-0.14735676,0.05868618,0.055485904,0.030714411,1.4212311e-05,-0.010272051,-0.12268113,0.031964567,-0.030241253,-0.0646038,0.057190634,0.04117513,-0.057425696,0.0023655428,-0.06239798,-0.036190715,-0.055781472,-0.02307476,-0.014983948,0.058426537,-0.0019930222,-0.02187082,0.13248491,0.16976051,0.009702387,-0.16967097,-0.03683614,0.027514555,0.10984746,0.08170362,-0.0668644,-0.068650045,0.041671135,-0.049928315,0.039668955,-0.118903905,-0.0019265102,0.052328553,0.030826755,0.12023174,0.075394236,0.17517015,0.060326602,-0.034458928,-0.038961306,-0.03802106,0.012234152,-0.0030025092,0.040010836,-0.033326667,-0.030103048,0.081567466,-0.034380753,-0.03493023,0.055324867,0.10299595,0.07748888,-0.14117242,0.09441705,-0.08354708,0.059628565,0.05018621,-0.08619127,0.0129209645,-0.117178276,0.0101115005,-0.04468806,0.10891669,-0.10507196,0.09672707,0.07131619,0.041901965,-0.062465865,0.0070116566,0.13641009,-0.014369964,-0.09073583,-0.045115888,0.034355763,-0.07902252,-0.08800774,0.09913728,0.016787509,0.016227031,-0.04892354,-0.01145954,0.010140279,-0.11823391,0.013684931,-0.003920673,-0.03400772,0.08072043,-0.082310766,-0.037215825,-0.124035574,-0.05970334,0.07596907,0.17544954,-0.009918517,-0.06819551,0.1491957,0.1667599,0.008409184,-0.026173472,0.009390223,-0.02959477,0.10021452,0.08142824,-0.15945338,-0.033903107,0.120327994,-0.07209818,-0.0015431159,0.051206704,0.005550193,-0.0024824915,0.062181868,0.033319134,0.033879325,0.034072623,0.005649029,-0.09790628,-0.056940243,0.09149582,-0.07936691,0.010167454,-0.028008131,-0.15248126,0.009331027,-0.08805323,0.035268962,0.05568067,-0.034872875,-0.0082200365,-0.02236565,0.05720302,0.024832191,-0.016945427,0.14229019,0.0522292,-0.13339473,-0.04663311,-0.16062886,0.00926801,-0.039830856,0.20858933,0.00413027,0.07189835,0.12363705,0.09767336,-0.032162067,0.07045174,-0.15501153,0.037320733,0.02297238,-0.029687364,-0.052466474,0.021347605,0.0007965544,-0.0132223535,-0.05397342,-0.034702156,0.24469174,0.0018380673,-0.046039447,0.0029770816,-0.13098785,-0.063844904,-0.117460094,0.058145106,-0.023888608,-0.01877633,-0.017152453,-0.015434239,-0.07984926,-0.094631396,0.0455252,-0.04304254,-0.061120115,0.0060646273,0.026880352,-0.05327278,-0.068309955,0.07300626,-0.06588774,-0.03456842,0.09468292,0.11982945,-0.039486025,0.026857227,0.0059537916,0.01445697,-0.025678413,-0.011389233,-0.037335567,0.10164673,-0.05849414,0.0065457174,0.012561929,0.08580083,-0.04174493,-0.06556328,-0.15103084,-0.010017409,0.16664898,-0.027532674,0.12702505,0.009384554,0.22680427,0.08465017,0.0035530753,0.11196558,0.10977551,0.057558816,-0.062520705,-0.07570322,0.025009857,0.0130634755,0.021854583,0.090934604,-0.06497654,-0.08370073,0.0958887,-0.015165412,0.03323696,0.0052733477,0.04075217,0.14062169,-0.07843868,0.020984014,0.049679007,0.0544737,-0.07805264,0.06881344,-0.010339725,0.0022039504,-0.11038132,-0.037285924,0.056018315,-0.13344462,-0.057053216,-0.0063069547,0.08363096,0.242006,0.041318078,0.035437,-0.14883615,0.009160594,-0.04161854,0.04301611,-0.021893086,-0.097355545,0.0036717996,-0.004590062,0.08187294,0.14484468,-0.052473787,-0.001909529,0.11827782,-0.059524033,0.053119265,-0.020657925,-0.046507757,-0.016062915,-0.0008922585,-0.034280412,-0.16674827,-0.036057502,-0.034725204,-0.026617864,0.049542103,-0.037689947,0.14459197,-0.085047126,0.10157579,-0.039060846,-0.11887263,-0.0063531115,-0.03485756,-0.12938668,-0.008995489,-0.035923224,0.015680254,-0.062307578,-0.009561243,-0.06467826,0.03207157,0.005913627,-0.06042155,0.041786157,-0.0075742835,-0.0028123737,0.039050303,-0.042607956,-0.030429555,0.0036608796,0.08594174,-0.022812761,0.037182804,0.09611169,0.0076584565,0.09659541,-0.01619539,-0.09357704,-0.013838214,-0.04012512,0.009182601,0.020407222,0.06592789,0.05052463,-0.025638686,0.06738571,0.09652565,-0.00024144388,0.09598233,-0.103119664,0.011645774,0.025914589,0.015864657,0.10111418,-0.02040044,-0.027835766,0.09025925,-0.06934749,-0.08196633,0.037474707,-0.03597646,0.04758733,0.087687634,0.021139195,-0.048684914,0.09559742,-0.011092639,-0.0449002,-0.022958389,-0.20370169,0.017755527,0.00946548,0.023606785,-0.03919885,0.010495326,0.04272637,-0.006158805,0.09783037,0.14629069,-0.0997021,0.07109449,0.074796066,-0.02116269,-0.016155612,-0.013928617,0.027807567,0.05047428,-0.1147652,-0.016402815,0.05798723,0.1838944,0.05067421,-0.20249592,0.1585209,-0.033350103,-0.009425336,0.0854984,-0.008861703,0.050816376,0.062249657,0.03391432,-0.053749427,-0.12197161,0.19293764,0.09695776,-0.027445305,0.07417203,0.056414142,0.042864095,0.11776178,0.099408,0.010711654,0.07099525,0.053900417,-0.04692577,-0.084969014,0.045687985,-0.12855995,-0.06512454,0.012426646,0.06711212,0.15309986,0.06962243,-0.0011026905,0.048539545,0.06686825,-0.028821355,0.106249064,-0.08579101,0.031416304,-0.13764288,-0.03254344,-0.112808,0.07121333,-0.012060692,-0.120040186,-0.018685939,-0.023343794,0.049990207,0.06053738,-0.036471568,-0.021623857,0.03993148,-0.0013991889,-0.030907309,-0.01590246,-0.059962355,0.06782999,-0.06831584,0.14356391,0.04368066,-0.04838915,-0.118476,0.06948354,0.022843268,-0.005932865,0.1534759,0.20050159,0.08413198,0.041194405,0.09971074,-0.067270935,0.06321211,0.069914706,0.049644466,-0.08727105,-0.08678196,0.047107022,0.015910946,0.006008421,-0.024069667,0.12972043,0.00908164,0.06828777,0.035968695,-0.032035876,0.047898952,0.116701506,0.04000141,0.00910323,-0.21894273,-0.09236394,0.12894373,-0.08102349,-0.10636755,-0.011020124,-0.15268913,0.059878528,-0.028294034,0.032407016,-0.09090011,0.068155594,-0.06516764,0.088570766,-0.045302667,0.026901944,0.094581984,0.068458244,0.11736483,0.009819191,-0.035125747,0.07238324,0.09973819,0.024029303,0.079696655,0.09945107,0.04656991,0.0012898459,0.06319218,0.031659663,-0.014565153,-0.16163401,0.11390535,-0.12563898,0.02175056,0.004765314,0.038923986,-0.051263563,0.094478704,-0.049207117,-0.008244077,0.022541428,0.008311056,-0.011204979,0.05616731,-0.10309225,-0.020296793,-0.0113321245,0.06497701,0.04101479,-0.17400298,-0.070494786,0.031804815,0.032190852,0.14322479,-0.09425424,0.044860445,0.0012003916,-0.12898487,-0.01926086,-0.11780316,0.0311773,-0.046531413,0.032379843,-0.11362603,0.008775475,0.10348019,-0.0035351403,-0.019043405,-0.037753984,-0.13268171,0.04867289,-0.06381148,0.057283916,0.11846765,-0.08586203,-0.16946366,-0.09199377,0.022312606,-0.13428287,0.034464747,-0.005225781,-0.052769475,0.08037862,-0.037997678,-0.1008608,-0.08254077,0.07893814,0.03365459,0.08738224,0.057767805,0.021486972,0.07390274,-0.099923894,0.049233515,-0.04768139,0.014041683,0.077887684,-0.027473515,0.085647695,0.0046540257,-0.059063595,-0.009737471,-0.06149515,0.013707239,0.060496468,-0.033806607,0.03158924,-0.0015762985,0.036324855,0.054482393,0.02858518,0.022181353,0.084238976,-0.026399322,-0.0538221,0.10648375,-0.21563593,-0.081621185,-0.017192908,-0.06702837,-0.069799624,-0.11026816,-0.060484014,-0.0063274787,-0.06678092,-0.10299703,0.049633823,-0.045075275,-0.015745366,0.07409634,-0.057290398,0.036141295,-0.21878958,-0.08297983,-0.010074327,-0.12289707,0.07420122,-0.09714191,0.08220266,-0.06217909,0.06714497,0.13185948,-0.006724341,-0.14356698,-0.12575677,0.017679187,-0.05995377,-0.056695793,0.027083488,0.060851566,-0.033486523,-0.09939106,-0.006915071,0.02408999,0.07290018,-0.105218634,-0.11919348,-0.13491648,-0.091933504,-0.0051738196,0.03220895,-0.049553163,0.008127872,-0.031749718,-0.034882277,0.0229243,0.1548833,0.011531679,0.020655002,-0.14906693,0.09759826,0.077189185,-0.0338528,-0.043166406,0.12889525,-0.08708524,0.017732281,0.09663854,0.0743681,0.00018068848,0.09058851,0.05621584,-0.05028127,-0.00069868733,0.06219858,-0.04038948,-0.009221298,-0.023794241,0.018074095,0.10966105,0.07247033,-0.058100734,0.09171666,0.19095643,-0.052571252,-0.120679185,-0.014549835,-0.096201174,-0.13325109,0.01015907,-0.12342914,0.08745262,0.14702503,-0.04452253,-0.006016183,-0.036035504,0.0044555776,-0.016760796,0.031619303,0.04445657,-0.10760592,0.09987701,-0.030037515,0.0047816443,0.00031882338,0.0787368,-0.04208153,-0.13256912,0.06766978,0.08892917,0.092069626,-0.020081542,0.023470962,0.055047587,0.024511615,0.12802708,-0.0921862,0.06573829,0.012614025,0.12754221,0.06276785,0.10290429,-0.05087264,0.024657875,-0.055815995,-0.116269,0.0808542,-0.062084973,0.025105985,-0.08952668,0.0023094222,0.043848164,0.04597566,-0.022804825,0.09109774,-0.10630364,-0.12671185,-0.027619269,0.00080113264,0.001347057,0.07047927,0.0338754,-0.0707744,0.05545932,0.0044852137,0.12403196,0.0038884042,0.06577275,-0.04625333,0.06016798,0.12316045,0.025246935,0.037941594,-0.010572134,0.049331628,0.066487946,-0.0405182,0.0097381715,0.049813375,0.04698335,0.053008642,-0.10844238,-0.15062936,-0.057385076,-0.083556995,0.09006176,-0.087630115,0.10858503,-0.031152014,0.061068818,0.18091153,0.15954801,-0.120269656,0.06677757,-0.05283636,0.057457406,-0.048529297,-0.1245996,0.048743546,-0.019889595,-0.033373646,-0.11921694,-0.08109535,0.000822307,-0.0057562003,-0.03888891,-0.17697504,-0.022092706,-1.6432947e-05,-0.106747255,0.07188788,-0.046785444,0.080302574,0.03978335,0.025439115,0.12752469,-0.04958795,-0.07673748,-0.038477823,-0.055042855,0.096673325,-0.019600315,-0.15371482,0.016930671,0.016927022,0.022397684,0.0153354835,0.14462474,-0.043020844,0.06317931,0.13799128,-0.073472515,0.028120905,-0.023100788,0.006828152,-0.003791964,-0.02480399,-0.06161767,-0.01745604,-0.06768738,0.16886275,-0.006571544,0.063784055,0.005062586,-0.008029436,0.04367961,0.040723078,0.124587215,-0.011521617,-0.04268193,-0.0964534,-0.115508884,0.007868445,-0.039228447,0.037873678,-0.063307755,0.00492159,-0.12032162,0.06340148,-0.07197558,-0.041012637,-0.07801237,-0.092583545,0.05947847,0.07272031,-0.03495601,-0.020369656,0.13736065,-0.15384416,0.04012518,0.053378012,0.04532663,-0.12702528,-0.0741153,0.08649287,0.07489736,0.13683595,-0.12121494,0.01901809,-0.014250903,-0.0010108914,-0.0780271,-0.02295722,-0.041556332,-0.08030611,-0.008384689,-0.007561797,0.025064975,0.021304186,-0.014674353,0.13830827,-0.021563169,0.045417357,0.122091495,0.09212574,0.059869774,-0.18010327,-0.12169683,-0.04338941,-0.012663114,0.03871617,-0.044385977,-0.011852019,-0.18724982,0.012541141,0.0018982035,0.040367674,-0.0908538,0.08178507,-0.0763704,0.017119354,-0.10183314,-0.015095133,-0.0638389,0.1384472,0.012301615,-0.009749875,0.058718495,0.10995075,-0.08620805,-0.06205204,0.18821506,0.08832852,0.033215612,-0.0026886056,0.06182165,-0.12187041,0.01273223,0.050779555,0.080641165,0.14573474,-0.19993062,-0.0064180703,0.14861536,-0.15655576,-0.041869592,-0.0053935754,-0.0066446313,0.11076658,-0.090279825,0.04769556,0.050468024,0.097355574,-0.059029315,0.07549347,-0.052251194,0.088362,0.1105369,0.14119488,-0.011023885,0.15250711,-0.023708504,-0.02502169,-0.020202762,0.049415234,-0.0542689,-0.0067097074,-0.030192252,-0.09727984,0.034532137,-0.056311682,-0.069759734,0.109575346,0.0001646859,0.12757738,-0.00841445,0.077005014,0.1294288,-0.005929818,-0.09285778,-0.097598895,-0.04589618,-0.065943174,0.1015772,0.025952466,-0.0014336476,0.10310776,0.1176096,-0.055116404,-0.026637694,-0.041253243,-0.10692519,0.16474186,0.12341508,0.027000591,-0.061644115,-0.05541056,0.05532358,-0.01869914,-0.06395729,0.03848844,-0.023489496,0.104457945,-0.021904532,0.057210464,0.01738632,-0.009435479,-0.05264893,0.13264793,-0.004834964,0.06485984,0.038195815,0.06353334,0.1795865,0.07431283,-0.058872357,-0.07602547,0.040907443,0.018355941,0.11361109,0.13188425,0.024834437,0.15904379,-0.010021402,-0.08306021,0.08843274,0.064568825,0.07541482,0.09538136,0.094059624,-0.006397244,-0.09680763,0.057479106,0.048861682,0.005618488,0.10890969,0.022104919,-0.13873525,-0.008767075,-0.03979602,0.13559477,0.03882617,0.09130283,0.042471323,0.023590552,-0.036010586,-0.0893694,0.108074985,-0.022692755,0.07201035,0.14582923,-0.09401496,0.091059215,0.1121039,-0.051780507,-0.04606342,0.03816736,0.00085452775,-0.0073957844,0.013938823,0.019930921,-0.032561015,0.018404972,0.015910562,0.005320861,0.07084941,-0.044321127,0.10877611,-0.2082413,-0.046341676,0.11911162,0.08133737,-0.06929801,-0.027872957,-0.0027362865,-0.06880826,0.047990758,-0.073356874,-0.12952413,0.04661906,0.1201328,0.020151542,-0.089351244,0.0047771316,0.05135927,-0.09764191,0.015392882,0.120420076,0.004015535,-0.0053969193,0.0033316673,0.099749215,-0.07946465,-0.096752346,0.1205783,-0.0915637,-0.07966355,-0.011286558,-0.09419642,0.0076246294,-0.031192852,0.061910324,-0.110024095,0.11568297,-0.0020202834,-0.052127477,0.009403972,0.020260569,-0.1459143,0.02539495,0.0338518,0.023560653,0.059953682,0.10215654,0.042518966,0.096753836,0.064453624,-0.037096333,-0.03798327,-0.0930425,0.017530598,0.06173021,0.021975072,0.08407189,-0.04151557,-0.03387847,0.10624742,-0.103032835,-0.06278551,0.04302817,-0.07553486,0.03271569,-0.06520203,0.124789126,0.085288435,-0.047543924,0.023285702,0.0028278003,-0.020712012,0.08807686,-0.04853805,-0.0031065545,-0.034048494,0.02196241,-0.064525925,-0.04183465,0.06975273,-0.026716376,0.13499247,0.0035503728,0.07112738,-0.17757855,-0.09042191,0.020284567,0.13331327,0.09029025,0.07202776,-0.123862326,-0.09239449,-0.0781962,-0.087306544,0.028043747,0.11694544,0.04015217,-3.929683e-05,-0.030859867,-0.036168437,0.03065672,-0.122343354,0.011547027,-0.011672834,-0.05500696,0.06313398,0.02677083,0.066668026,-0.019414851,-0.0063933786,0.11329505,0.043689143,0.064576976,-0.030574553,-0.018489266,-0.0035804166,-0.0633945,-0.061912887,0.030946909,0.061102916,-0.085665576,-0.017451206,0.008831983,0.14067025,-0.14056042,-0.1307767,0.10988311,0.041746873,-0.010470985,0.04685644,0.046014976,0.049498353,-0.016934194,-0.040199567,0.012808976,-0.04682106,0.1769972,-0.032422237,-0.009010762,-0.12538275,-0.057558242,0.041673467,-0.012058074,-0.05630695], "fc1.weight_shape": [4, 348], "fc1.bias": [0,0,0,0], "fc1.bias_shape": [4], "fc2.weight": [-0.45105106,-0.8189359,0.431407,0.38721347,0.7383421,-0.07241776,-0.48426518,-0.3646606,-0.22496517,0.563717,1.1501358,-0.21936437,-0.28544632,-0.015222731,0.19750194,-0.22905627], "fc2.weight_shape": [4, 4], "fc2.bias": [0,0,0,0], "fc2.bias_shape": [4], "move.weight": [0.0012114932,0.004552288,0.00025788855,-0.012414891,0.0036973704,-0.0008731498,-0.00059061486,0.013435115,-0.019612163,-0.017477488,-0.0076124794,0.016437313,-0.03421457,-0.004879586,-0.0055684727,0.0034768442,0.004048105,-0.00999076,0.012551713,-0.0059259874], "move.weight_shape": [5, 4], "move.bias": [0,0,0,0,0], "move.bias_shape": [5], "aim.weight": [0.026823815,-0.0111899385,0.016494779,0.0046425844,-0.0042474987,-3.290443e-05,-0.0010464068,-0.0018641452,0.0119182095,0.008719113,0.0035962327,0.010210932,-0.01150012,0.0023461697,0.005629587,0.006981318,0.0073072887,0.0004338455,-0.013355798,0.0075357384,-0.001764557,0.02887767,-0.0027660856,0.010183366,-0.02137879,-0.0005004481,0.015533727,-0.007827614,-5.6517798e-05,0.006564676,0.017890893,-0.00011532858], "aim.weight_shape": [8, 4], "aim.bias": [0,0,0,0,0,0,0,0], "aim.bias_shape": [8], "fire.weight": [-0.004361984,0.00090967386,0.0013221083,-0.0017783807,0.005217288,0.009548176,-0.0031829413,0.0053081145], "fire.weight_shape": [2, 4], "fire.bias": [0,0], "fire.bias_shape": [2], "util.weight": [0.0049658436,0.0070995893,0.013163169,-0.005484109,0.004903514,-0.009608633,0.007055077,-0.009060949,-0.010831424,-0.009534537,0.019082358,-0.00012967536], "util.weight_shape": [3, 4], "util.bias": [0,0,0], "util.bias_shape": [3], "loadout.weight": [-0.015116733,-0.0107654845,0.0015965638,-0.0062104147,-0.010291621,-0.0053167366,-0.018655812,-0.012011644,-0.015497216,0.011016063,0.010409698,-0.013166315,-0.01165428,0.0060484195,-0.0078122914,0.011607009], "loadout.weight_shape": [4, 4], "loadout.bias": [0,0,0,0], "loadout.bias_shape": [4], "value.weight": [-0.007358863,0.0047469926,-0.0041642617,0.008055226], "value.weight_shape": [1, 4], "value.bias": [0], "value.bias_shape": [1]};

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
  return { move: move, aim: aim, fire: fire, util: util };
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
var LAYERS = null;

function layers() {
  if (LAYERS === null) {
    var out = {};
    for (var i = 0; i < LAYER_NAMES.length; i++) out[LAYER_NAMES[i]] = prepLayer(LAYER_NAMES[i]);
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

function forwardNet(x) {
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
