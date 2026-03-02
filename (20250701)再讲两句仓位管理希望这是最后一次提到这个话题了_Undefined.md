# 再讲两句仓位管理，希望这是最后一次提到这个话题了

 **Author:** [Undefined]

 **Link:** [https://zhuanlan.zhihu.com/p/645308153]

前排提示，以下内容**对主观交易做短线交易比较好应用**，纯量化仓位管理从编程逻辑上较难实现，如果你是半量化比如我在 [https://zhuanlan.zhihu.com/p/596413328](https://zhuanlan.zhihu.com/p/596413328)里面提到的那样（出入场时人工会干预一下），那么也会有所帮助。完全纯量化的也可以看看专业做主观是个什么套路，也许可以打开新思路。至于中长线或以上，那这篇文章与你无关，中长线对于市场的分析方式和入场标准与短线根本不在一个框架内，不感兴趣的可以直接划走。

**总结提炼**

首先必须强调，既然是主观，在**行情来了**的时候，就多少发挥主观的一些灵活性，不要把自己限制的太死，大部分人一生做交易赚的就是行情的钱。但**没有行情，**每日做普通的交易的时候，建议反过来不要有过多的灵活性，你的交易与交易之间应该有一定的可比性。你可以理解为没有行情的时候，你做交易应该有一定纪律，就像做量化一样，而行情来的时候，你就不要像量化一样固定的太死，发挥好你的主观优势。

**赔率比胜率重要**

第一，我们之所以认为交易的赔率比胜率重要，是因为如果做主观，几乎一共就两种不同的胜率。要么你认为某个机遇有40%-50%的概率能成，要么你认为某个机遇有60%-70%的概率能成，也就这样了【注意，这里说的都是入场时的初始概率，随着你入场后得到越来越多的信息，你对概率的判断是要有更新的】。特别精确的胜率在主观交易里对决策的意义不大。因为你要做的是市场自然展现给你的机遇，而不是你强行从盘面中找出来的机遇。市场展现给你什么样的胜率和赔率，你就做什么样的胜率和赔率。如果你说你算出来有一个30%胜率的机遇（先知道胜率），但是可能有10倍赔率的机遇（然后你再算出了一个赔率），以为值得一做。但我认为你这个10倍很可能是硬生生找（编）出来的赔率，你是因为知道这个策略胜率低，强行要求高胜率，你很可能是希望市场能走到哪里（或者市场有较低几率走到哪里），而不是市场展现给你的有较高概率会到达的实际赔率。

如果某个策略胜率低也能挣钱，那可能是最后统计的结果，但是你在做每一次交易的时候，**要争取的依旧是高胜率+高赔率**（而不是争取只能低胜率高赔率，或者高胜率低赔率）。因此至少有大概一半概率能成，才有必要去考虑，这才可以说是市场展现给你的机遇。不管结果最终是可以是低胜率高赔率，或者高胜率低赔率，但那都是结果，而不是你要争取的目标。因此做主观胜率几乎就只有两种，要么你认为某个机遇有40%-50%成的概率能成，要么你认为某个机遇有60%-70%成的概率能成。

如果你想做高胜率策略，这当然是可以的（我也建议新手采取高胜率策略），但是在当下的市场环境里，不成熟的交易员运用高胜率策略大多意味着赢一次赚不了多少，但亏一次有可能会亏很多（比如你错一次可能会亏赢四次才赚出来的钱）。如果你看某位交易员（HFT和量化不算）做高胜率策略，胜率确实很高赚的也不少，那概率是他对盘面的认知和把控比较好，而不是他采取了一个多么神奇的高胜率策略。他能看出来这是一个机会，而我可能看不出来这有什么机会。他可能认为这里有风险，而我不认为这里有风险。做高胜率策略绝对是看水平的，反而是做高赔率策略，相对来讲对市场理解不用那么充分（尤其是价格变动的细节的把控），仅分析“价格走到哪里前都不应该遇到特别巨大的阻力”也经常能够吃到饱。

言归正传，既然“要么你认为某个机遇有40%-50%的概率能成，要么你认为某个机遇有60%-70%的概率能成”【这里说的都是入场时的初始概率】，那我们怎么知道某个机遇好与不好，某个机遇是否要重仓？因此需要提前预估赔率。同样都是五六成概率能行的机遇但是赔率高，你就可以稍微加一点仓位。如果出现七八成概率能成，同时还有高赔率，那你就应该重仓。但需要得强调这个预估是建立在市场展现给你的走势和你深刻的分析的基础上。但如果你是“提前已知这个机遇胜率不高，所以我要强行找一个更高的赔率”，那几乎没有意义。

**如何正确计算赔率？**我之前有写过文章，大致你可以理解为当价格走到哪里，你就能够被深刻的证实你判断错了的位置来放你的止损，这是你盈亏比中的“亏”。而你通过市场走势，动能，形态等一系列因素分析到“假设价格发生运动，价格可能一直运动到x处，都不会遇到太多的阻力”那么这个位置x就是你的潜在盈利点（这是你盈亏比中的“赢”），你最好通过这种方式来计算你的盈亏比。当然，如果你的入场点不是单一的某个或某两个点，而是区间分布来scaling out，那确实会麻烦一些，但这也是个熟能生巧的过程。如果你出场也大量分布在不同的点（且点与点之间距离相差较远），那么我建议你将不同的出场点视为不同的交易。你大概可以理解为入场是一起入的，但是出场每一个都是单独的交易。（所谓单独的交易就是假设你没有其他同向持仓，这就是你当下唯一的交易。）当然，你不需要精准的算出你的盈亏比，你大概应该能知道“这个机遇比今天早些时候的几个类似胜率的其他机遇看上去盈亏比要更好，所以没准仓位可以重一点”就够了。

但假如赔率类似，那必然是胜率高的重仓，胜率低的轻仓。两者并不冲突，只是判断胜率相对来讲比判断赔率更难一些，所以我这里强调的是如果你水平一般，那么注重赔率比较简单一点，所以“赔率比胜率重要”。

（剩下的建议看这部分的原文，这里只是对细节的一些补充） [https://www.zhihu.com/question/337519430/answer/3064286145](https://www.zhihu.com/question/337519430/answer/3064286145)

  


**而且我不建议当你稍微有盈利的时候，就将你的止损拉平到入场的位置来获得一个Free trade（免费的交易）**。既然你的上面已经大概算过这个交易的潜在赔率，你迅速将止损拉到Free trade的位置只是增大了出场的概率而已。如果你没有较低的交易成本，那么我建议你与其选择三次小亏，不如选择一次中亏。当然，如果你觉得还是反复小亏在心理上比较舒服，你怎么舒服怎么来就行。只是许多机构是像我说的这样来教育交易员的，毕竟如果你的仓位很小，那么你小亏就小亏，但等你的仓位大到一定程度的时候，我提到的这种入场思路是必须学的。

但有一位读者就以为我的意思是一直不挪动止损线（或移动止盈线），以为我的意思是“要么亏损出场，要么赢钱之后做反向”。这当然不是我想讲的意思，只是因为价格经常是呈阶段性发展的，当价格向下一个阶段发展时，你就可以把你的止损放在上一个阶段中的合理位置。你当然是要移动你的止盈止损线的，只是不是进场之后马上就移动罢了。一般移动止盈止损线往往是你确实不知道当下是不是应该出来，但是你已经有不少浮盈所以你想保护你的盈利。毕竟如果你非常明确的知道当下应该出来了，直接出来就得了。

**价格发展很有可能一开始比较清晰，后来越来越不清晰。直到你能在当下找到同样多的理由来做多和做空，你把你的止盈止损拉到一个可以保护你盈利的位置上（一般是上一个价格发展阶段中，买方/卖方占显然据主动或者有技术分析求得的具有保护作用的位置）【最好是放在如果价格突破x，那么市场的风格/劲头/动能明显的切换了的位置，这代表了如果价格走到这里，你入场的理由就已经完全不存在了。如果你找不到合适的维持你仓位的理由，那这个时候你就可以止盈出来。这和我上面一直说“你应该把止损放在一个，‘如果价格走到这里，你就能够被证实你是错误的位置’”是异曲同工的。】**

如果你入场之后，价格马上就实打实的进入下一个发展阶段，那么你移动你的止损线也没有问题。但不要说你开始有一定盈利了，就移动你的止损线**（你不应该单纯因为盈利的数字而移动了止损线，你应该判断价格是否已经发展到下一个阶段了）**。当然，如果你要是做量化，那么量化程序可能没有办法准确识别所谓“价格的发展阶段”，所以使用了条件移动止盈或者更简单的指标止盈，但那是没办法的办法。

  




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

