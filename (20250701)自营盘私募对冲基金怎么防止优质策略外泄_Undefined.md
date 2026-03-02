# 自营盘、私募、对冲基金怎么防止优质策略外泄？

 **Author:** [Undefined]

 **Link:** [https://www.zhihu.com/question/475138607/answer/2044038979]

策略分为方法论和具体参数。

参数的部分带不走，因为需要投研团队的持续投入，而市场风格总在变。

方法论的部分可以带走，但是一般也不会有什么天才策略，大多都是现有的策略在不同情况下组合一下，大多都很经典没什么保密的必要。

机构胜于散户的最主要原因，合规的部分是靠极低的交易成本和背后一套风险管理仓位管理，散户很多时候是挣钱的，只是没有方法论或者动机来主动止盈止损。不合规的，主要靠内幕和抢跑，看看didi 看看新东方，下手前好几天就有人开始抛或者做空了，敢说毫无风声滴水不漏可是笑死个人。好多会议决定事项，中午就开完会了，下午休盘后再公布，但有心机的，一边开会一边就偷偷“转播”，尤其是好多人参与研讨的重大政策，上午开完会，预定当天下午5点公布的消息，一般消息发布前行情都跑了一大半。所以说做时间的朋友不如做领导的朋友。如果你盯盘，检测异动，有极低的交易成本和较高的抢单率，做抢跑或超短线，或许值得一试。但交易成本优势和抢单率优势，都在机构手里，你自己的单子还要靠机构给你挂，也没有实时lv2数据（一般你也没钱买lv2数据，市面上卖所谓lv2的，大多都是累积切片的伪lv2，骗骗散户的玩意），你想赢才怪。

所以机构的策略，很多散户也用不了。再加上更多时候，机构的主要收益是依靠1.做市，2.为散户提供服务赚无风险点差，手续费，3.咨询费和增值服务，4.承售企业投融资业务，包括发债发股的手续费，5.vc/pe投融资。自营投资部门大多也承接单子给企业套期保值为主。就算是机构真正自营交易部门，大多也是赚手续费，管理费。偶尔有一两个成功的产品/策略/基金，就是为了装点门面的。能稳定赚无风险的大钱，干嘛天天在市场里镰刀对镰刀？这个东西说它是策略，其实更多是靠牌照，之后靠拉人头，就说给企业承售债券，你都在这家机构做ipo了，发债能不在他这里做？增发能不在他这里做？基本上你从哪家机构做第一次投融资，你再想从资本市场投融资，基本就离不开这家机构了。这客户资源才是护城河，人走了，企业关系也能带走？人家企业看得起你是因为你坐的位置和在投行内部的影响力，你还在干，董事长和你称兄道弟，你一走，多半董事长马上换新兄弟。

去机构干过的，懂得就懂，细节不说了。

结论就是，机构赚钱不靠策略，机构的策略一般散户用不了，某一机构的策略其他机构几乎不可复制因为很多时候依赖背后的团队和市场环境除非整个团队一起搬家，策略大多是勾引散户或大众砸钱的噱头，本质上很多还是靠等风口，真正一些特别成功的策略也会不断精进和演化，你带走1.0版本源代码，不代表人家3.0没有质的飞跃。



---

唔，可能不知道被哪个大佬翻牌子了，一篇很早前写的回答突然流量就多了起来，使其获得了和内容水平不相符的关注度。正常来讲机构的策略会有保密工作，但我看流水线和保密工作下面有人写了，所以我就换个思路。我假设题目里貌似是讲的假设整个源代码泄露，或者整个核心思路泄露，而不是说一个人蚂蚁搬家。我核心只是说大部分“量化策略”结果都一般，而且基金只是机构生态圈里一个比较小的部分，自营交易部门更是为了装点门面，交易部门提供的收入占总收入比例很低（虽然也有监管因素，但其实是能稳定赚无风险的大钱，干嘛天天在市场里镰刀对镰刀？）。我自己对量化这里的经验只要在私募里，而且我只做风控，所以其实我写量化的东西偏见较大，只能侃侃而谈，而且我只是在研究生读的量化金融，后期基本都是在做主观，因此我写主观交易的部分比较详实，感兴趣请点击我头像，看我写的各类其他回答或文章。  
  




---

  


**拜托，觉得我写的还可以的，点个赞吧……点个赞对你可能不是很大的负担，但对我是极大的鼓舞，谢谢！**

**如果你想支持我，我不收你们的钱，请进我的文章列表里多给几篇文章和回答点点赞就行，谢谢！**

下面是我以往的文章推荐，感兴趣的可以随意翻看一下（分为“纯交易类文章”和“金融通识类知识类文章”），一般写的还是不错的，不会白白浪费你的时间。

**以往纯交易类干货文章**

[https://zhuanlan.zhihu.com/p/714315555](https://zhuanlan.zhihu.com/p/714315555)

[https://zhuanlan.zhihu.com/p/671967279/](https://zhuanlan.zhihu.com/p/671967279/)

[https://zhuanlan.zhihu.com/p/27906716872](https://zhuanlan.zhihu.com/p/27906716872)

[https://www.zhihu.com/question/308088754/answer/103001261733](https://www.zhihu.com/question/308088754/answer/103001261733)

[https://zhuanlan.zhihu.com/p/683712993/](https://zhuanlan.zhihu.com/p/683712993/)

[https://zhuanlan.zhihu.com/p/683826807](https://zhuanlan.zhihu.com/p/683826807)

[https://zhuanlan.zhihu.com/p/693089215](https://zhuanlan.zhihu.com/p/693089215)

[https://www.zhihu.com/question/337519430/answer/3064286145](https://www.zhihu.com/question/337519430/answer/3064286145)

[https://zhuanlan.zhihu.com/p/15870073358](https://zhuanlan.zhihu.com/p/15870073358)

[https://www.zhihu.com/question/308088754/answer/103001261733](https://www.zhihu.com/question/308088754/answer/103001261733)

[https://zhuanlan.zhihu.com/p/645308153](https://zhuanlan.zhihu.com/p/645308153)

[https://zhuanlan.zhihu.com/p/667864978](https://zhuanlan.zhihu.com/p/667864978)

[https://zhuanlan.zhihu.com/p/15245623630](https://zhuanlan.zhihu.com/p/15245623630)

[https://zhuanlan.zhihu.com/p/663223639](https://zhuanlan.zhihu.com/p/663223639)

[https://zhuanlan.zhihu.com/p/553404643](https://zhuanlan.zhihu.com/p/553404643)

[https://zhuanlan.zhihu.com/p/670077448](https://zhuanlan.zhihu.com/p/670077448)

[https://zhuanlan.zhihu.com/p/671675496](https://zhuanlan.zhihu.com/p/671675496)

[https://zhuanlan.zhihu.com/p/596413328](https://zhuanlan.zhihu.com/p/596413328)

[https://www.zhihu.com/question/320412295/answer/2288404031](https://www.zhihu.com/question/320412295/answer/2288404031)

[https://zhuanlan.zhihu.com/p/7639517905](https://zhuanlan.zhihu.com/p/7639517905)

[https://zhuanlan.zhihu.com/p/659720478](https://zhuanlan.zhihu.com/p/659720478)

[https://zhuanlan.zhihu.com/p/620840847](https://zhuanlan.zhihu.com/p/620840847)

[https://zhuanlan.zhihu.com/p/620855403](https://zhuanlan.zhihu.com/p/620855403)

[https://zhuanlan.zhihu.com/p/623855558](https://zhuanlan.zhihu.com/p/623855558)

[https://www.zhihu.com/question/416603410/answer/3083521959](https://www.zhihu.com/question/416603410/answer/3083521959)

[https://zhuanlan.zhihu.com/p/635294798](https://zhuanlan.zhihu.com/p/635294798)

[https://zhuanlan.zhihu.com/p/20641982765](https://zhuanlan.zhihu.com/p/20641982765)

[https://zhuanlan.zhihu.com/p/1916800354785403367/](https://zhuanlan.zhihu.com/p/1916800354785403367/)

  


**以往通识类知识类干货文章（包括非交易相关）**

[https://www.zhihu.com/question/654579609/answer/116557485467](https://www.zhihu.com/question/654579609/answer/116557485467)

[https://www.zhihu.com/question/308088754/answer/103001261733](https://www.zhihu.com/question/308088754/answer/103001261733)

[https://www.zhihu.com/question/659355007/answer/3544171255](https://www.zhihu.com/question/659355007/answer/3544171255)

[https://zhuanlan.zhihu.com/p/682069370](https://zhuanlan.zhihu.com/p/682069370)

[https://zhuanlan.zhihu.com/p/572774127](https://zhuanlan.zhihu.com/p/572774127)

[https://zhuanlan.zhihu.com/p/573423118](https://zhuanlan.zhihu.com/p/573423118)

[https://zhuanlan.zhihu.com/p/576798825](https://zhuanlan.zhihu.com/p/576798825)

[https://www.zhihu.com/question/21382418/answer/2541312229](https://www.zhihu.com/question/21382418/answer/2541312229)

[https://zhuanlan.zhihu.com/p/427877227](https://zhuanlan.zhihu.com/p/427877227)

[https://www.zhihu.com/question/25738675/answer/1946531737](https://www.zhihu.com/question/25738675/answer/1946531737)

[https://zhuanlan.zhihu.com/p/718743442](https://zhuanlan.zhihu.com/p/718743442)

[https://www.zhihu.com/question/475138607/answer/2044038979](https://www.zhihu.com/question/475138607/answer/2044038979)

[https://zhuanlan.zhihu.com/p/567362464](https://zhuanlan.zhihu.com/p/567362464)

[https://www.zhihu.com/question/58152485/answer/2701589943](https://www.zhihu.com/question/58152485/answer/2701589943)

[https://www.zhihu.com/question/60003550/answer/2619188435](https://www.zhihu.com/question/60003550/answer/2619188435)

[https://www.zhihu.com/pin/1550645632540614657](https://www.zhihu.com/pin/1550645632540614657)

[https://www.zhihu.com/question/617732981/answer/3171437218](https://www.zhihu.com/question/617732981/answer/3171437218)

[https://www.zhihu.com/question/35163926/answer/2482986754](https://www.zhihu.com/question/35163926/answer/2482986754)

[https://zhuanlan.zhihu.com/p/427877227](https://zhuanlan.zhihu.com/p/427877227)

[https://zhuanlan.zhihu.com/p/468894649](https://zhuanlan.zhihu.com/p/468894649)

[https://zhuanlan.zhihu.com/p/469702393](https://zhuanlan.zhihu.com/p/469702393)

[https://zhuanlan.zhihu.com/p/1905573229059372526](https://zhuanlan.zhihu.com/p/1905573229059372526)

[https://zhuanlan.zhihu.com/p/499659697](https://zhuanlan.zhihu.com/p/499659697)

[https://www.zhihu.com/question/1896846135957644613/answer/1897048494230967576?write](https://www.zhihu.com/question/1896846135957644613/answer/1897048494230967576?write)

[https://zhuanlan.zhihu.com/p/554171920](https://zhuanlan.zhihu.com/p/554171920)

[https://www.zhihu.com/question/50011944/answer/3076369822](https://www.zhihu.com/question/50011944/answer/3076369822)

[https://zhuanlan.zhihu.com/p/1919734459634292341](https://zhuanlan.zhihu.com/p/1919734459634292341)

