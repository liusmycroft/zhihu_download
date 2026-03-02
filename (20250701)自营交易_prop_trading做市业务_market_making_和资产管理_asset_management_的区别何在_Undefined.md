# 自营交易 (prop trading)、做市业务 (market making) 和资产管理 (asset management) 的区别何在？

 **Author:** [Undefined]

 **Link:** [https://www.zhihu.com/question/25738675/answer/1946531737]

prop主要指的是拿自己的钱，有可能是一个机构拿自己的钱，也可能是某个交易员拿自己的钱

自己在家做交易也可以是prop trader，虽然我推荐去机构里学习一下，因为自己交易会养成很多坏习惯，同时因为没人交流，跟不上市场变化，就需要经常学习，而且很孤独。市面上有prop shop就是专门给独立交易员在一块交易的地方。这样有种在“上班”的感觉，但本质上是个网吧，每个人租个工位。prop shop也许会提供付费交易员教育，有时也和牛散合伙，shop里面有配置很好的电脑，很多屏幕，自带梯子且非常非常快的网络，不间断电源etc，本质上就是个网吧，你租个位置而已，什么配置看给付多少钱。prop shop（也就是prop交易员的线下交易中心）最大的优势在于round turn手续费低廉，正常一笔交易（一买一卖一round turn），如果在cme这类交易所，你需要付大概5美金每次每手，学名叫commission（中文译作佣金） 。而在prop 做，大概只需要7美分。手续费的巨大差异，直接限制了散户能做的策略类型，稍微高频次一点的scalp（点差）类，波动率类，做市类，动能类的策略就都无法实现。只能去做相对而言更长期的策略。手续费和网速一起，这决定了是否能够快速止损，快速抓住短期机遇，和滑点的可能性。

交易员的交易思路和普通散户一般是不同的，散户倾向于预测时间和价格，交易员（尤其受过专业训练的）一般更倾向于读order book（DOM）【这里后来我写了几篇文章，请参考我下面的“交易员的脑回路”系列】，来加入一段趋势，也许会是在回撤时候加入一段趋势，但是很少有人特意在大趋势下对抗趋势，而亏钱散户经常做这些。

做市是一种策略，本质上是依靠价格会在范围内区间波动，所以在小波动范围内反复低买高卖，高买低卖。之所以称之为“做市”是因为你一边买一边卖。举个例子，假如之前镇子上没有鞋店，但有鞋匠想卖鞋子你就无条件收，有人买鞋子你就无条件卖，你就创造了一个“鞋子的流通市场”。

做市类策略的delta应该是0（也就是你不应该持有太多某一方向的持仓），否则就会off set。现在做市基本都没有人在做了，很累，而且bot能做的比人类好的多。做市可以用小资金，但是一般推荐大资金，因为如果出现较长时间的趋势，你可以off set非常多而找不到交易对手，一般做市的杠杆率非常低但是高频，这样能够避免上面提到的风险。这就决定了大资金，有硬件优势（系统/网络优势，algo快速反应优势）能获得高频抢单率的做市策略会成为接近无风险套利，如果资金量小还靠人来盯着，在波动率较大的市场，大概率一日内爆仓。

预测未来相对来讲是比较难的，所以预测中长期趋势是有一种叫“投研部门研究员”的职业。相对而言，你的策略越短期，对预测未来的需求就越小。绝大多数人，与其说是能“预测未来”，更多的是“运气不错”。相对而言，越是高频，需要的运气就越少，技术就越多。就如听打排位，如果你今天的战绩决定了你今天能不能吃上饭，那么是期待队友带飞，还是还是苦练技术争取自己压家呢？  
  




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

