# 关于美股的暗池（或者单纯只是猜测皇上每天用金锄头锄地）

 **Author:** [Undefined]

 **Link:** [https://zhuanlan.zhihu.com/p/7639517905]

直到今天还有人跟我犟“NYSE增加交易时长到22小时就是为了作恶（我不想把所有阴谋论一条一条debunk，就所有阴谋论我一律称为“作恶”吧）”

这篇文章是对下面回答的补充，尤其讲一下Dark pool（暗池）的存在，以及为什么交易所价格现在本身就很难体现“价值发现”。

[https://www.zhihu.com/question/2133881618/answer/15708990147](https://www.zhihu.com/question/2133881618/answer/15708990147)

先不说我之前已经有一篇文章了，那篇文章就已经讲的很具体了，哪怕那篇文章里的东西哪怕都不提，最简单的，请问美国光股票有多少交易所？1家？2家？都不对，美国光股票就有13家交易所，当然最主要的只有两家，但是就“NYSE增加交易时长”而言，NYSE反而不是领头者，其中美国有些小的stock交易所早就支持24小时交易了而且是27X7全天候可交易，而期货期权更是早就23小时交易了。你可别以为这11小交易所就不值一提，因为北交所成交量更低，但你说北交所不是交易所吗？

光在美国正经在SEC注册的交易所（所有标的）就24家，算上“实际业务就是在美国，但是filling上因为各种原因，把注册地址各种群岛，然后在美国搞LLC的然后自称是交易所”的机构没有上千家也有几百家。你要理解“交易所”类机构的竞争真的是很激烈。正经大交易所绝大多数改交易规则，除了强制执行SEC和立法的要求，绝大多数真的就只是为了争客户，至少这次NYSE增加交易时长就是这样。

你要问竞争有多么激烈呢？这就不得不提到dark pool了。所谓dark pool就是在“各家机构自己的交易平台上的成交量”，意味着你的交易根本不通过交易所，你直接在比如“高盛自己的24小时内盘交易系统”里就完成交易了。目前SEC推测，美股每天大概有50%的交易是在dark pool进行的（dark pool不是一两家，而是一个统称，就和X网一样）。再考虑到各家机构的dark pool某种意义上半算实时交易所，大多数不需要近期成交的，比如forward和swap都不算在里面。意味着美国正经的股票证券交易所所承载成交量可能只有全部证券成交量的1/3。然后这还不算上CFD这种根本不交割的大军，然后还不算其他衍生品。

以币圈举例，假设有一种币，既可以在链上交易，也可以私下转让，现在来了，在链上的每日交易量只是每日成交量的1/3。那么你认为这个链上的成交价所代表的价值是公允价值吗？如果你的想法是“像这种摸不清虚实的币，狗都不买”。可有趣的是，美股现在就是这个情况，你怎么办呢？我觉从“价值发现的角度”，交易所的数据能代表1/3的“竞价过程”就已经谢天谢地了。毕竟能辅助体现“价值发现”美股的CFD，Notes，CDS（违约掉期）等等成交量算上（直接和价值发现相关，不包括期货/期权/期权的期货/期货的期权等等），最后算下来真正能体现“价值发现”而记录在交易所的成交量只会更低。但你有更好的东西来体现公允价值的办法吗？答案是没有，交易所的价格就是唯一可选的参考物。所以这东西完全就是比烂，你没有更好的办法，就只能拿最不烂的办法先用着。


> 从事实的角度会有一些做arbitrage（套利）会大致维持dark pool和当前的公允价值在合理区间。但考虑到在dark pool不仅匿名，挂单量和成交量也是匿的，而再大一点的量就可以直接定制一个note，forward或swap，所以虽然交易所的价格和dark pool有arbitrage，但并不代表arbitrate使得Dark pool的价值发现被转移到了交易所的价格中。

事实上NYSE再不扩展交易时长抢市场就已经快被dark pool抽干了，你知道NYSE交易所不管开不开门，dark pool的交易所是随时开门的，哪怕是周末。如果我着急想买但交易所不开门，完全可以在dark pool上直接交易股票而完全不通过交易所，而且有一些dark pool是面向散户的（我记得robinhood和schwab都有自己的面向散户的darkpool），你不让散户在有更好的保护机制的正经交易所里交易，他们的dark pool里做交易只会更加偏离公允价值。更不要说跟交易所抢市场的还不只是dark pool，有24小时连轴转的crypto，24小时的外汇，24小时的CFD，23小时的期货，23小时的期权，等等。

你要理解美国所有的交易所都是私营的，全部都是要挣钱的，你要不赚钱，你就会被收购。这也就是为什么 CME 交易所变成了CME Group，ICE交易所变成了 ICE Group。（顺带一提ICE的LV2数据是真的贵，贵到大部分非机构交易者从来不碰。但是，你在ICE的LV3数据比CME要便宜的多，稍微有点规模的机构都可以买，而CME的LV3则完全是天价，当然，对于大部分用LV1数据都是delay data的散户而言，这都是完全无关的内容）

就dark pool而言，NYSE就为了和其他dark pool抢市场，它自己就有一个dark pool。没错，交易所自己就有一个“ge 他自己 ming”的分支，你可以理解为“柯达公司，在日本开始卖卡片相机不久，就觉得我也得进电子相机市场”或者 “De Beers发现人造钻石确实卖的不错，于是赶紧亲自下场制造人造钻石抢市场。”所以，连交易所自己都是打不过就加入，没得说的。

现在你要问了，正经大交易所例如NYSE，难道经常改交易规则吗？答案是确实还算经常改，所有“规则”类改动都算上，一年一两次（但多数不影响散户和数据商）比较大的改动平均每三年一次，特殊时间点（比如Covid）可以随时改，那你可能会说这也太不严谨了，随时都能改，因为事实就是随时都能改（征得SEC同意的前提下）。所以你要理解这个世间一切都只是比烂。并不是说这个交易所有多好，而是这个交易所相对来讲还算是可以的。或至少这家企业有着深厚的护城河，以至于偶尔作恶人们也没办法，类似的例子就比如说某个“蓝色爪子”的公司。但考虑到美国的“交易所”行业竞争这么激烈，本身就证实了NYSE也没有做得很过分。

你可能会问，这么经常改不出问题吗？答案是，每次改完会有出问题的，因此大部分机构在前几天都会小心翼翼的，他们的风控也会紧紧盯着生怕一点差错，所以一般就算出问题，风险可控，大部分公司就算出现问题也不会让外部知道，想办法把这个问题包起来，自己想办法消化掉亏损。但也有偶尔因为交易所改规则直接把公司干没的，比如knight capital，这也就为什么大部分机构遇到这种事情都瞒着不说，直到危机大到不可解决，因为股价是真的能清零，比如knight capital。实际上每次改完都有出问题的，我能举出好几个，但鉴于说的例子越多，有些人就越相信阴谋论，而我发这篇文章本质就是告诉大家不要信阴谋论的，也没有心思给大家做case study，我就不在此多多举例了。我只想让你们知道改动这些改动不是针对某一个国家或某一个企业，而是每次都有自己系统没适配新规则而巨亏的，只不过上次中招的里面包括了一家中资罢了，我上一篇回答的评论区里还提到电力和天然气期货在2020之前就经常有负值也是真的，你要是还不信，那就只能……金锄头，金锄头，金锄头。

如果你想看dark pool的成交量，这里有个网站，[https://chartexchange.com/](https://chartexchange.com/)，但精准度完全无法保证。因为他们貌似是自己写了一个AI程序来大致推算。就刚刚说的dark pool本身是隐匿成交量的，所以说到头也全靠猜。要我说就是现代人被惯的，你们要是当初做过外汇，外汇这个品种从一开始就没有成交量（既没有单数也没有笔数，只有价格变化的次数，我不清楚是到什么时候才开始大概能猜到笔数的，不过肯定在ECN对接大部分做市商和结算商系统以后。）反正是直到今天，外汇市场也没有一般意义上的成交量，这几百年不一直也就这么过来了吗？

还有些别的想说的，但是感觉写的可能就太长了。

所以你要知道，我们都只是在improvise，在makeshift，在surmise，在conjecture

在“历史就是死人名字”和“历史就是使人明智”中make do

永远要记住，你要是比好，谁都不好，只能比烂。

所以，最好的办法其实还真的是“管你有什么内在价值，我就只在你价值上升期做个波段罢了”反而是人间真理，你把你的心肺都爱在“某只公司”的“股票”上，相信“内在价值”，反而与赌无益，况且你也不知道“披露的财报”是不是真的。 毕竟你永远无法得知真正的“公允价值”，都是只能看到“公开的那一部分”，罢了。

  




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

