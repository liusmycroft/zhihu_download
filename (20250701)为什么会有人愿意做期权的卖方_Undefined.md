# 为什么会有人愿意做期权的卖方？

 **Author:** [Undefined]

 **Link:** [https://www.zhihu.com/question/60003550/answer/2619188435]

我看其他的回答，已经把期权的各种叠加图形，和希腊字母讲的很清楚了。

也有很多人讲到，可以利用不同的期权单据组合出图形形成“区间突破才赚钱”，“区间不突破才赚钱”，“在某个区间内才赚钱”等图形（我最下面会上图解释）

但实际上我给你们更简单的说法。就是大部分人一般不会专门去卖裸call（也就是价格越高，亏得越多，亏损无上限，但是挣的有上限，也就是权利金）。会卖call的一方面是像其他答主说的“有现货可以对冲”或者“为现货寻求对冲”，另外一方面则是应和上面说的“为了组合出固定策略图形所以必须要卖call”。

而即使有对冲，也并不需要以手上有现货的方式而进行。因为“手上有现货用期权作对冲”需要的资金量是很大的，如果手上没现成的现货，则需要加杠杆来购入现货。在这点上现货加杠杆需要的成本比直接用期货（自带杠杆）要多的多。因此大多数人和机构选择“用期货作为期权的对冲”。

而事实上，除了对于股票现货有期权（Options on stock）以外，还有对于期货的期权（Options on future）。也就是说锚定的价格和标的并不取决于现货，而取决于期货。举个一个例子，你可以购买在三个月后行权的“六个月后交割的期货”。虽然对于“个股期货的期权”的流动性大多不高，但是“股指期货的期权”流动性还是相当充足的。而事实上这里面玩法也很多，但是再讲就乱了，一是这个对于绝大多数投资者而言完全是天书，二是平时确实没必要用这么麻烦的，一般都是很特殊的需求。

我一直想写一篇“利用期权一些指标（比如不同方向的开仓比例）检测潜在的期权不足额对冲，并利用不足额对冲去赌期权到期日期货短暂高额波动（因为期权大多数对冲确实是在期货中进行），连动现货做双边回归套利”，但这东西我想想就麻烦，还得上一堆图，一直就懒得弄。

  


我下面上几个图。

![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-39284ddaf58a49a00d68fb56efc9abf3_720w.jpg)  


https://www.oreilly.com/library/view/the-bible-of/0131710664/app01.html

  
  
没看过期权基本策略的我大概说一下，X轴是标的的价格，Y轴是你的盈利/亏损。你的策略取决了你会形成哪个图形，如果你的XY坐标落在红色的线上就是亏损“赤字”，亏的程度根据Y轴确定，落在绿色的线上反之（事实上并不完全准确，因为还有标的本身的权利金的成本，但是大概意思是没错的）

很显然，根据上图，可以组合成“区间突破才赚钱”（long straddle）/（long strangle），“区间震荡才赚钱”（short straddle）/（short strangle），或者更高级的“区间震荡才赚钱但是假设区间突破了，亏损有上限”（short iron butterfly）/（short iron condor）

但是除了这些常见的图形外，还可以组合出更高级的

![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-f6e6ed269d03abca96c39bc20a01741a_720w.jpg)  
![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-53e1e690b339c108ad98901e6262cc10_720w.jpg)  
![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-2b7885dbdef3531658cde8b2c7122a0c_720w.jpg)  
![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-635f6e361992fadbacbe9474a0cff874_720w.jpg)  
![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-3084d5bf1da410713cd7e036b229de8d_720w.jpg)  
![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-8f4fedd72b1cf4da10c52bef31d7f921_720w.jpg)  
![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-a75eb3022435764a554391c12f3c35cb_720w.jpg)  
来源：The Bible of Options Strategies: The Definitive Guide for Practical Trading Strategies

by Guy Cohen

虽然这本书我其实没读过，我只是知道这本书很有名，而且正好我能找到附表……

![]((20250701)为什么会有人愿意做期权的卖方_Undefined/v2-c3433d369d8d687ef4a6a155bc87ef1a_720w.jpg)  
  


  


【重要】因此总结：1.为了有些图形你必须卖call/put，上面很多特殊的图形都需要既买又卖，而这些图形不进可以使你对策略有更多的灵活性，比如“我认为某股票价格会区间突破，而且向上突破的概率更大，但也有向下突破的可能”，那么就可以根据你这个观点组合出“区间突破就赚钱，但是向上突破赚得多，向下突破赚的少，如果没有区间突破就会亏”的图形。同时机构也可以把这些组合出的图形包装成特殊的“结构化产品”来进行发布，满足部分高净值人士的特殊金融需求。2.即使单纯做卖方，也可以对冲，对冲方式很多。 3.各种其他希腊字母的套利策略（我不深入讲，不过网上有人讲的比我清楚多了）。

  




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

