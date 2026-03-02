# 解释：为什么推荐做主观短线交易时，在波动性持续下降时最好减仓。

 **Author:** [Undefined]

 **Link:** [https://zhuanlan.zhihu.com/p/1954836871722038081]

我不记得之前曾经哪篇文章写的在市场波动性高的时候，你要尽可能多的赚钱，在大多数年份（今年这种不算）一年总共大概只有100个交易日是不仅市场走势清晰而且波动性又比较高的。所以你必须争取在100个交易日的时间里，狠狠赚足一年的钱，而不是见好就收，因为你总会遇到不赚钱的行情。

但为什么在较高的波动性下比较容易赚钱？为什么波动性降低的时候我建议你接受盈利水平下降，而不是增加仓位？提这个话题，是因为有些读者总认为从短线的微观层面上，高波动性下的市场运动逻辑和在低波动下市场运动逻辑是一样的，但其实运行的逻辑是不一样的，进出场的难易度也是不一样的。

首先，为了防止扯皮，我还是要反复反复强调。我说的内容大部分都是针对于短线主观交易，如果非短线非主观，下面的内容可能不一定能用得上，但是你了解一下别的市场参与者是怎么做怎么想的，总不是一件坏事。

先说进出场，在较高的波动性下，如果你决定入场但是手速不够快或者脑子不够专注使得价格溜走的时候，你往往不必追价格，价格有极大可能会扫回来，给你再一次入场的机会（哪怕是做的突破或扫损）。出场的时候也是一样，假如你认为你的决策错了，价格有可能冲上来给你一个更优的止损价格（止盈也是同理），只要你在入场的时候价格有一定的动能（不至于入场后马上就浮亏），哪怕价格短时间不利于你，不利于你的总时长往往也是比较短的，有的时候在你没反应过来的时候，或者犹豫要不要现在就出场的时候，价格就又回正了。对于某些比较考验随机应变能力的走势，你只需要一个位置较远的应急止损，一般不需要吃太久的浮亏。而在低波动性下，你在入场之后必须马上挂上“如果价格到这里我的判断就失误了”的止损，因为低波动性下一共就没有多少机会，你要大亏一次往往好几天都平不回来。如果在这几天又亏了一次你就更不好平回来就会很磨心态。

从盈利角度，在较高的波动性下，即便推了一波之后的回撤的绝对值比往常更大，但市场一般在绝对数上会走的也远得多。也就意味着即使你出入场做的并不优秀，最后可能依然是一个收益很高的结果。而在波动性低的时候，如果你进出场位置不能反复斟酌“提前出入场”和“追市出入场”的“市场可能的走势”，而被迫追价格进出场，那么很可能会损失你很大比例的盈利（这还是得假设你赚到钱了）。

波动性高的时候，你可能不需要具体的斟酌加仓的位置，只是觉得价格“以我希望看到的方式跑起来了”，就可以加仓，具体位置不用太在意。但波动性低的时候“加仓”和“以前没仓位，现在入场”本质是同一个事情，对于加仓的位置就要重要的多。

从价格的询价与运行逻辑上差别也很大，在波动性较高的时候价格往往会在一些比较明显的技术分析的位置给出一定的反应或反馈，也有更大的概率价格精准的停止或反向在某一个技术分析的位置（就好像市场的底和我预期的位置分毫不差）。会给人一种“我所钻研的技术分析很管用”的错觉。

所以如果在波动性低的时候能赚钱的人，在波动性高的时候就记住“不要总认为价格更有可能会区间震荡”基本上就能做的不错。而在波动性高才能赚钱的人在波动性低的时候几乎稳亏。但问题就是大部分人都是在市场波动性较高或引起一定的财富效应的时候才入场，于是他们入场的时候就是在一个技术分析比较管用的时间段，等波动性下来了，技术分析不那么管用的时候并不知道“我所钻研的技术分析很管用”是错觉。当然如果在低波动性时段一直在亏，大部分人最终也会把仓位减下来的，但问题往往是大部分人在高波动性的时候已经赚了一些钱，反而是在波动性下降的时候有足够的本金“可以放大仓位”，同时又觉得你已经研究出一定的门道了，或者因为之前已经赚了钱，所以高看了自己的水平。反而用同样的底层策略在波动性降低的时增加仓位，以求获得相同的盈利水平。

虽然我没有说波动性有收缩时候就该减仓位（这里说的是总可用仓位）。但是如果波动性这几天有明显收缩的时候，除非是突破周级或区间级的大区间，至少不要轻易的加大总仓位（这里说的是总仓位指的是原先你可以做10手，不要变成你最大仓位是20手。但不代表你现在有5手持仓，不能加满到10手。）

有的读者可能会说，那既然主观交易问题这么大，做量化是不是都能避免这些问题？答案是，确实上面说的很多问题都是主观才会遇到的，做量化可能不遇到这类问题。不过大部分人的量化程序不能很好处理“复杂环境和背景下需要随机应变的”走势。而做主观最大的优势就是对于复杂背景环境，复杂市场状态下随机应变的处理。量化在利用波动性止损和移动止损的过程中，避免了人性上的弱点的，同时把许多做主观的优势也放弃掉了。我在国庆期间会发一篇文章，标题大致可以叫“为什么即使做好了充分的规划，做了符合决策的交易，但具体的入场位置很多都只是一念之间。论，即视感与短暂动能（大致这种标题）”所以最终只是在哪里做tradeoff（取舍）罢了。

  




---

有读者询问我如何理解波动性，什么叫波动性？其实，波动性的大小本质是市场询价速度的快与慢，跟今天的振幅没有绝对关系，是在说价格像水一样流动且具有柔韧性。要非得想给它量化就以相同的参数做zigzag，然后把当天的zigzag总长度加在一起。但即使使用zigzag也只能求得近似值，而不是正确的理解方式。你得先能够理解什么样的行为叫询价，什么样的行为只是在区间震荡，或者说价格在毫无目的的飘。然后要尝试理解今天是不是价格反复的在进行询价，然后要理解这个询价的速度快与慢，价格是否有柔韧性？我说价格像水一样的流动，以一种很有韧劲的方式在积极进行询价，听起来很抽象，但是多看看K线图，实际上不难理解。

说这个事情是实际上我写文章的时候完全没有想到需要解释什么叫波动性在我看来，这种对市场理解方式是理所应当的，但是和大家想的却不一样。借这个问题也是感叹，我有时候知道大家的理解方式和我的理解方式不一样，但没想到差别这么大。不能笼统的说散户的思路浅层吧，但是确实有一些散户只有很浮于表面的理解。之前也有读者问我怎么提升，但除了自己多想“为什么价格会移动，为什么价格这样移动”，然后根据我那篇如何建立盘感的文章去主动建立即时感[https://zhuanlan.zhihu.com/p/714315555](https://zhuanlan.zhihu.com/p/714315555)这篇文章，确实是没有什么好办法。



---

  


**拜托，觉得我写的还可以的，点个赞吧……点个赞对你可能不是很大的负担，但对我是极大的鼓舞，谢谢！**

**如果你想支持我，我不收你们的钱，请进我的文章列表里多给几篇文章和回答点点赞就行，谢谢！**

下面是我以往的文章推荐，感兴趣的可以随意翻看一下（分为“纯交易类文章”和“金融通识类知识类文章”），一般写的还是不错的，不会白白浪费你的时间。

**以往纯交易类干货文章**

[https://zhuanlan.zhihu.com/p/714315555](https://zhuanlan.zhihu.com/p/714315555)

[https://zhuanlan.zhihu.com/p/671967279/](https://zhuanlan.zhihu.com/p/671967279/)

[https://zhuanlan.zhihu.com/p/27906716872](https://zhuanlan.zhihu.com/p/27906716872)

[https://www.zhihu.com/question/308088754/answer/103001261733](https://www.zhihu.com/question/308088754/answer/103001261733)

[https://zhuanlan.zhihu.com/p/1929987529140048384/](https://zhuanlan.zhihu.com/p/1929987529140048384/)

[https://zhuanlan.zhihu.com/p/683712993/](https://zhuanlan.zhihu.com/p/683712993/)

[https://zhuanlan.zhihu.com/p/683826807](https://zhuanlan.zhihu.com/p/683826807)

[https://zhuanlan.zhihu.com/p/693089215](https://zhuanlan.zhihu.com/p/693089215)

[https://www.zhihu.com/question/337519430/answer/3064286145](https://www.zhihu.com/question/337519430/answer/3064286145)

[https://zhuanlan.zhihu.com/p/15870073358](https://zhuanlan.zhihu.com/p/15870073358)

[https://www.zhihu.com/question/308088754/answer/103001261733](https://www.zhihu.com/question/308088754/answer/103001261733)

[https://zhuanlan.zhihu.com/p/645308153](https://zhuanlan.zhihu.com/p/645308153)

[https://zhuanlan.zhihu.com/p/667864978](https://zhuanlan.zhihu.com/p/667864978)

[https://zhuanlan.zhihu.com/p/15245623630](https://zhuanlan.zhihu.com/p/15245623630)

[https://zhuanlan.zhihu.com/p/1954836871722038081](https://zhuanlan.zhihu.com/p/1954836871722038081)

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

