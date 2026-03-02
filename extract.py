import re

# 读取输入文本（你可以把你的数据保存为 urls.txt，或直接粘贴在这里）
text = """
[https://zhuanlan.zhihu.com/p/1969307789743588210](https://zhuanlan.zhihu.com/p/1969307789743588210)

[https://zhuanlan.zhihu.com/p/714315555](https://zhuanlan.zhihu.com/p/714315555)

[https://zhuanlan.zhihu.com/p/671967279/](https://zhuanlan.zhihu.com/p/671967279/)

[https://zhuanlan.zhihu.com/p/27906716872](https://zhuanlan.zhihu.com/p/27906716872)

[https://zhuanlan.zhihu.com/p/1944809418110800789/](https://zhuanlan.zhihu.com/p/1944809418110800789/)

[https://www.zhihu.com/question/308088754/answer/103001261733](https://www.zhihu.com/question/308088754/answer/103001261733)

[https://zhuanlan.zhihu.com/p/1969307789743588210](https://zhuanlan.zhihu.com/p/1969307789743588210)

[https://zhuanlan.zhihu.com/p/1929987529140048384/](https://zhuanlan.zhihu.com/p/1929987529140048384/)

[https://www.zhihu.com/question/418378495/answer/1957012096362476489](https://www.zhihu.com/question/418378495/answer/1957012096362476489)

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

[https://www.zhihu.com/question/654579609/answer/116557485467](https://www.zhihu.com/question/654579609/answer/116557485467)

[https://www.zhihu.com/question/308088754/answer/103001261733](https://www.zhihu.com/question/308088754/answer/103001261733)

[https://www.zhihu.com/question/659355007/answer/3544171255](https://www.zhihu.com/question/659355007/answer/3544171255)

[https://zhuanlan.zhihu.com/p/682069370](https://zhuanlan.zhihu.com/p/682069370)

[https://zhuanlan.zhihu.com/p/1933154598920623810](https://zhuanlan.zhihu.com/p/1933154598920623810)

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

[https://zhuanlan.zhihu.com/p/1950516490399900149](https://zhuanlan.zhihu.com/p/1950516490399900149)


"""

# 方法1：如果你从文件读取（推荐）
# with open('input.txt', 'r', encoding='utf-8') as f:
#     input_text = f.read()

# 使用正则表达式提取所有 URL（匹配 (...) 中的内容）
urls = re.findall(r'\]\((https?://[^\s\)]+)\)', text)

# 去重并保持顺序
seen = set()
unique_urls = []
for url in urls:
    if url not in seen:
        unique_urls.append(url)
        seen.add(url)

# 输出
for url in unique_urls:
    print(url)