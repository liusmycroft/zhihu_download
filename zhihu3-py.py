import requests
import time
import json
import os

# 配置
BASE_URL = "https://www.zhihu.com/api/v4/members/xu-ze-qiu/answers"
TOTAL_PAGES = 200
LIMIT = 20
OUTPUT_FILE = "dump.json"

# 构建完整 headers（注意：:authority, :method 等是 HTTP/2 伪头，requests 不支持，需移除）
HEADERS = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-encoding": "gzip, deflate",
    "accept-language": "zh-CN,zh;q=0.9",
    "cookie": "_zap=960d4c00-9f51-48b2-9efe-23fd2b3dcf97; d_c0=HPeToY8texqPTvqAUqFHrs4Co_6knL2OnUg=|1747722932; __snaker__id=ylLMdk903ZsWosFZ; q_c1=4efdb6f878c040e18e1de0f3b3b45589|1747727013000|1747727013000; edu_user_uuid=edu-v1|2d331494-ca24-400b-ab74-eb61cdb3ebe4; _xsrf=1kGXLEa4baihuOD3STERXR9ue5J4pwF3; __zse_ck=005_=OJ=wmhiXOb1o9aG6haGnRkmiUnLa4sKRltga5OitFvH0Gh6odGJN5EWTQ1TVa2qhNyGAgaGlo5bGMCkHUw7xZflvDi756TJEJF6lwByoNNB1LbziyzZbOSeqIHu6yc9-lTnmDgkC5Pa90scJaOBGkA+6keXJBAyRo27vHylSI1rRe8jU+rHjZDN6DD62wZJ8N+BsRrd/lBCb90LqI6xUSrmTb4PtK+MmZtm/UmDPmzidBPbQ6x6vldn9zWBe2GAP; Hm_lvt_98beee57fd2ef70ccdd5ca52b9740c49=1770001313,1770097360,1770608286,1771048471; HMACCOUNT=331775FE61B5451E; SESSIONID=Qxjhnc36hke4m3EHBvYQqFv9cC2H5De4mNlPr3awve8; JOID=Vl4RCk0MUsV612n4eUTWlkdBSYNjXyiiHbsIyUJmO6JDtVi_MxtTVx7Xafd7lDSG5a1EjqPFJ-mCrMUGRONl6Sg=; osd=VFAcAUoOXMhx0Gv2dE_RlElMQoRhUSWpGrkGxElhOaxOvl-9PRZYUBzZZPx8ljqL7qpGgK7OIOuMoc4BRu1o4i8=; captcha_session_v2=2|1:0|10:1771051787|18:captcha_session_v2|88:bzE4OTZkQXZ5TGRwU2dEeFhEQS9RTlhMUHdHeTV6MDR6SS9xekZpaFk3djNvYkNkYmZyRmw2UnpTK29Mb3F1Zw==|43509cf73f314fafb9801016d684230587c605db8b803bd9d0ec8e8d6feef82f; DATE=1747727001035; cmci9xde=U2FsdGVkX19LVoBuQ782zOTqbukmaKK0NW1XQRMUFNBraIwbZqCxodRs5K0bNoKjr1UXPigjq+0PX4s0JMVQ6w==; pmck9xge=U2FsdGVkX1++MkuCVTwhqVcWPYjlnCoJfJB8JrCmBac=; crystal=U2FsdGVkX19KpjJUVcwl26Q+ZqgCug6FYCP0AgEZzkLo79FXBXmCsqxcMC7frkZfjPS4pFfg1PX8T0vmh+njQuacjC7jxB2GdaLjEv8wDC66kz4Y0G2FJgzGEmMkYK/SO8TVhC0kr2KUCJyNAz3Q3SIfeYJY9LXShxJUxznh2MQT0iRX0C/hS7qPtg4N5lejINj3ObReC4QSCbOEueWhW92Q+zrlfDhnqIzCrVro1WXWuJKYkWone20xHeQjKGLP; assva6=U2FsdGVkX1/FU9CtrA1Czbfq6b94cRi3/heqwrj1Yw0=; assva5=U2FsdGVkX1/Tpok/p9flWnxULF7KjANdTzGRX5kyeiyf3bCuz4y3jq5HJRt3v8eVKgUI2K854Tu1CHD/aWH57Q==; vmce9xdq=U2FsdGVkX1/D2SAGMsFzmeluyDVA+LzNhDnAXEjiaHmx1+FZQ7cCr6sqRHCZ39GU2E7jWi9YemfhBBW6yECNbMHzTJZYGfh+85i/ieuEMVwfV6C3AyN2hqQ3rl5Tj2XuzcXMg2N2LWcHP7xkQsSyyCg2jtw5tpEg3T0fLuYYHf0=; gdxidpyhxdE=6U%2F38E8m6uJuO2rdjPbm8VfA4Sc36TO6O8wY2g30IgpS8o%5CXDEObJc%5CucOa6V5mIaqmxET9RVN%5CCi48zco30mmkTNJc%2B78t3xQsIhSP9NQjlH6vR%5CKYbYEkueOC2j7dP9fb%2F9J73mmIAW9TdywAQdeL12Wn0phQ7ir9LUr6%2F3k8eP0DK%3A1771052689109; o_act=login; ref_source=people; expire_in=15552000; z_c0=2|1:0|10:1771051807|4:z_c0|92:Mi4xb3hXR0F3QUFBQUFjOTVPaGp5MTdHaGNBQUFCZ0FsVk5IMmw5YWdETFJaTEp1ZGNMajgySlpKSzZKYUgzTUttN1ZB|62d9dedc941c8439c9d2f0c2fda270064017857bcbd89dd255a7e5bf90e2e012; Hm_lpvt_98beee57fd2ef70ccdd5ca52b9740c49=1771051921; BEC=f7bc18b707cd87fca0d61511d015686f",
    "priority": "u=0, i",
    "sec-ch-ua": '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "none",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
}

# include 参数（保持原样）
INCLUDE = "data[*].is_normal,admin_closed_comment,reward_info,is_collapsed,annotation_action,annotation_detail,collapse_reason,collapsed_by,suggest_edit,comment_count,can_comment,content,editable_content,attachment,voteup_count,reshipment_settings,comment_permission,created_time,updated_time,review_info,excerpt,paid_info,reaction_instruction,is_labeled,label_info,relationship.is_authorized,voting,is_author,is_thanked,is_nothelp,reaction,vessay_info;data[*].author.badge[?(type=best_answerer)].topics;data[*].author.kvip_info;data[*].author.vip_info;data[*].question.has_publishing_draft,relationship"

all_answers = []

for page in range(TOTAL_PAGES):
    offset = page * LIMIT
    params = {
        "limit": str(LIMIT),
        "include": INCLUDE,
        "ws_qiangzhisafe": "0",
        "offset": str(offset),
        "sort_by": "created"
    }

    print(f"正在请求第 {page + 1}/{TOTAL_PAGES} 页 (offset={offset})...")

    try:
        response = requests.get(
            BASE_URL,
            headers=HEADERS,
            params=params,
            timeout=10
        )
        print("aaa")
        response.raise_for_status()  # 如果状态码不是 2xx，抛出异常
        # 打印前 200 字符用于调试（避免打印整个 HTML）
        content_preview = response.text[:200].replace('\n', ' ').strip()
        print(f"  响应预览: {content_preview}...")

        # 尝试解析 JSON
        try:
            data = response.json()  # 或者用 json.loads(response.text)
        except json.JSONDecodeError as e:
            print(f"  ❌ JSON 解析失败: {e}")
            print(f"  响应头 Content-Type: {response.headers.get('content-type')}")
            # 可选：保存错误页面用于分析
            with open(f"error_page_{offset}.html", "w", encoding="utf-8") as f:
                f.write(response.text)
            time.sleep(0.5)
            continue

        answers = data.get("data", [])
        all_answers.extend(answers)
        print(f"  成功获取 {len(answers)} 条回答")

    except Exception as e:
        print(f"  请求失败: {e}")

    # 无论成功与否，都 sleep 500ms
    time.sleep(0.6)

# 保存到文件
print(f"\n共收集到 {len(all_answers)} 条回答，正在保存到 {OUTPUT_FILE}...")
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(all_answers, f, ensure_ascii=False, indent=2)

print("✅ 完成！")