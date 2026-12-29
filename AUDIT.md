# 2026-10-22 对抗式审核记录

## 审核边界

本轮以官方公开定价、速率限制、免费规则为证据，**未登录用户账号**，未取得真实 API Key 测试；“资料已核对”不是“本人已领取且可以调用”的承诺。保留项目名 `FreeToken`、GitHub 仓库和当前静态站 URL，避免不必要的 SEO 地址迁移。

## 事实核对：已修正

| 对抗假设 | 查证结果 | 改动 |
|---|---|---|
| Hugging Face Free 月送 $0.10 | 官方现行定价为 Free 用户每月无包含积分 | 改为「无普适免费额度」，新增纠错指南 |
| 阿里云百炼只是模糊的“可能送” | 官方明确北京地域新人模型额度、90 天及用完即停规则 | 晋级为经公开资料核对的试用资源，并增加领取步骤 |
| Cerebras 可以永久免费 | 官方推广为需支付方式、一次性 $5、30 天 | 标记限期试用，注明信用卡要求 |
| 所有硅基流动模型免费 | 官方价格页只有部分具体模型标免费 | 示例精确到型号，保留按模型区分标签 |
| Cloudflare 每日 1 万请求 | 实际每日 10,000 Neurons，部分模型另需付费计划 | 显示实际计费单位 |
| Groq 全模型每天 14,400 请求 | 免费限额按模型变化，举例 gpt-oss-20b 为 30 RPM / 1,000 RPD | 不做全平台统一数字保证 |
| Gemini 全平台免费 | 部分模型有免费层，速率按项目及模型，需 AI Studio 查看 | 取消“统一 200 万 Token/日” |
| 反向代理 = 官方永久免费 | 无法等价，可能涉及隐私、账号和服务条款 | 与官方免费层分开在扩展目录 |

## 对抗式角色

1. **新手视角**：明确区分 Free API、试用、按模型、待核验与无免费额度；新增中文领取教程。
2. **审计视角**：每个已核对条目必须具备官方公开来源和日期；不以二手帖子替代。
3. **开发者视角**：保留准确的单位、限额与模型 ID；用代码质量门禁确保 README 和网站一致。
4. **安全视角**：不收集 Token、不托管共享 API Key；建议环境变量、限额、轮换和失败降级。
5. **搜索引擎视角**：不改旧首页 URL，使用 canonical、robots、sitemap、静态渲染实体内容；教程回答不同的真实搜索意图。
6. **商业视角**：保留官网和微信作为次级 CTA，优先满足资源查询，不强制跳转、不弹窗逼单。

## 风险与下一轮必要检查

- GitHub Actions 不能在缺少 Pages 配置时自动启用站点。需要有权限的仓库所有者在 Settings → Pages 选 GitHub Actions。
- 无百度、Bing 站长平台真实搜索词数据；暂不能评估 CTR 或排名变化。
- 官方政策变化快，需要以官方定价为准；核验日期不得自动伪装为“今天”，必须人工确认后更新。
- 所有卡片为**静态预渲染**，没有向第三方发送 API Key 的操作。
- 浏览器侧筛选的人工视觉验收，以及线上 HTTP/交互验收要等 Pages 成功部署后执行。

## 来源总索引

- Google Gemini：https://ai.google.dev/gemini-api/docs/pricing
- OpenRouter：https://openrouter.ai/pricing
- Groq：https://console.groq.com/docs/rate-limits
- Cloudflare：https://developers.cloudflare.com/workers-ai/platform/pricing/
- SiliconFlow：https://siliconflow.cn/pricing
- 阿里云百炼：https://help.aliyun.com/zh/model-studio/new-free-quota
- Cohere：https://docs.cohere.com/v2/docs/rate-limits
- Cerebras：https://www.cerebras.ai/pricing
- Hugging Face：https://huggingface.co/docs/inference-providers/pricing

最后人工核验：2026-10-22。

## 2026-11-18 新增限时福利验证

- **七牛云 Conatus**：官方活动 https://www.qiniu.com/ai/free-models/conatus-2026；实名认证每日 1 亿 Token；充值单笔大于 100 元才能提升至每日 10 亿（不当作免费无门槛）；仅 `qiniu/conatus-free`；当时公布的活动截止时间为北京时间 2026-11-30 23:59，后续变更见 2026-12-29 记录、额度不结转、无生产 SLA。
- **微信小程序成长计划**：官方规则 https://docs.cloudbase.net/ai/ai-inspire-plan；小程序 10 亿 Token / 10 万生图，报名截至 2026-12-31，申领后有效 6 个月。仅小程序和云开发支持场景可抵扣，非通用开放 API 额度。
- **华为 CodeArts Agent**：2026-11-18 初记为体验版每月 500、新用户 4,000。2026-12-16 按现行计费页更正：体验版月套餐积分为 0，新用户 300，4000 只给学生认证；每日签到见活动页。属于编程产品积分，未计入 API 主表。
- **Fireworks Muse Glimmer 30B**：官方公告 https://fireworks.ai/blog/train-muse-glimmer-for-free；仅 2026-11-30 前指定模型 SFT/DPO/RL 训练免费，推理与评估仍计费；未计入 API 主表。
- 本轮从 https://x.com/aiwarts/status/2123044832000036934 获得研究线索，但 **X 原帖正文无法独立读取**，不能推断其内容，也不将二手消息当成上述政策的证明。全部新增事实由服务商官方页面支撑。
- 新增条目独立记录 2026-11-18 核验日；未复查的旧条目仍保留 2026-10-22。未执行账号登录、KYC、API 实调及真实额度领取；截止时间与模型支持可能变化。


## 2026-11-28｜AI 产品权益目录增量审查

- 追加独立台账 data/ai-benefits.json 和可搜索指南 guides/ai-benefits.html，33 项、六个平台。原 API 数据条目及其历史核验日保持不变。
- 官方公开说明与媒体/社区证据分层；账号内未验领、活动截止不明及小豆赠额不作确定承诺。GitHub Models 标为失效；不将会员附赠 API 和免费产品积分混作通用 Token。
- 更新首页入口、README、生态目录、llms.txt、sitemap；扩展原有自动审查以检查新增台账与 HTML 顺序、来源、分类及 README 一致性。
- 未执行真实账户领取、充值或超额扣款测试；页面发布由原有 Pages 工作流验收，最终以部署状态及访问结果为准。


## 2026-11-29｜AI 视频生成免费额度专题

- 新增独立台账 data/video-generation.json 与专题页 guides/video-generation-free.html，覆盖 11 项资源；不把视频 Credits、秒数和月度成片数并入普通 LLM Token 主表。
- 官方来源包括智谱 API 定价与模型概览、阿里云百炼模型价格、Runware Startup Program、Google Flow 帮助中心、Dreamina、PixVerse、Replicate、Google Vids、Adobe Firefly、HeyGen 和 Runway。
- 专题明确标注地区限制、额度重置、积分过期、免费次数上限、水印、输出分辨率、商用许可和申请审核；Runware $1,000 为最高申请额度，不保证获批全额。
- 新增首页入口、README、llms.txt、sitemap 与自动核验；公开政策核对不代表个人账号已领取或真实生成测试。
- Runware API 低价示例单独标记为付费参考价，不冒充免费额度。


## 2026-12-16｜近期免费额度复核

- 线索窗口约 2026-12-13 至 2026-12-16。X 全量归档检索因接口权限未完成，补充检索使用公开网页。每条以官方页面为准，未登录领取，未做接口压测。
- API 主表新增 openKylin Token 中心、Vercel AI Gateway Fish Audio（至 2026-12-31）、Stability AI 25 credits、deAPI 绑卡后 $5。硅基流动按当天价格页重写免费型号，Xing4.1-Preview 标为付费。
- 权益目录新增 WorkBuddy 国际版签到、TRAE 中国版积分与会员 Agent Team、华为云码道签到/新用户/学生、Qoder Bot、摩尔线程 Coding Plan、Freebuff。Hy4 flash 改为已失效。DeepSeek V4.1 Flash 1214 的「免费到 12 月 31 日」当时标为待核验；同日稍后按 @WorkBuddy_AI 官方帖改为可领，见下节。

## 2026-12-16｜WorkBuddy 国际版 DeepSeek 限免改为可领

- @WorkBuddy_AI 于 2026-12-14 宣布 DeepSeek-V4.1-Flash-1214 已上线并免费到 12 月底，附图收据为 PAID $0、FREE TILL DEC 31：https://x.com/WorkBuddy_AI/status/2132550219271479469
- 2026-12-15 再次宣布 DeepSeek V4.1 Flash 免费到 12 月 31 日：https://x.com/WorkBuddy_AI/status/2132724791874637946
- workbuddy-ds-flash 改为限时活动，入口 https://www.workbuddy.ai/ ，截止 2026-12-31，调用不扣积分。国内版 workbuddy.cn 不套用这条。订阅与定价文档仍按积分消耗描述，但不把这条限免继续标成待核验。混元 Hy4 Flash 仍为已结束。
- 同日调整：撤下首页顶部独立置顶条；按用户确认微信小程序成长计划已下架，将其从首页卡片、providers 主台账和 README 主表移除，原首屏第一张卡片位替换为 WorkBuddy 国际版 DeepSeek V4.1 Flash 1214 限免卡（workbuddy.ai 国际版，别下错 workbuddy.cn）。权益目录第一位、权益页「优先检查」和 README/llms.txt 的 WorkBuddy 说明保留。
- 未收录：TokenRouter（中转站）、阿里云 Token Plan 新客五折和未经官方证实的 7000 万 Token、需私信申请的 Codex 兑换码。
- 目录现为 25 个 API 资源、12 个平台的 42 项权益。

## 2026-12-29 七牛云活动复核

[活动页](https://www.qiniu.com/ai/free-models/conatus-2026) 将结束时间列为北京时间 2026-12-31 23:59。基础档要求实名且符合风控要求，每个账户每天共享 1 亿 Token，额度用尽即停。单笔到账充值超过 100 元才可升级，多笔不累计。只核对公开规则，未验证个人资格。其余条目保留各自核对日期。
