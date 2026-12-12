# Changelog

按 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) 记录面向使用者的变化，版本遵循 [Semantic Versioning](https://semver.org/)。

## [Unreleased]

## [0.1.1] - 2026-12-12

- 采用 Apache-2.0 开源，发布包附许可证；提示词行为与已有评测证据保持不变。
- 将 ¥9.90 买断购买定位为自愿支持，保留已有买家权益。
- 补充 WorkBuddy 独立 ZIP 导入说明。
- SKU 客户端迁至 [fengclient/skills](https://github.com/fengclient/skills)，后端独立维护。旧标签与发布包保留。

## [sku-verifier 0.1.1] - 2026-11-06

- 发布供独立安装验收的 SKU 核验客户端预发布包，包含运行脚本、接口说明、服务地址和支付宝买家组件安装指引。
- 示例文件改名为 `dongfang-shuye-tea-500ml.json`，消费者示例采用东方树叶茉莉花茶 500 mL，替换占位品牌。
- 每个核验任务 ¥0.99，同订单报告可恢复领取；真实买家付款及完整报告交付尚待验收。

## [0.1.0] - 2026-11-03

### Added

- 通用 Deep Research 提示词创作流程，支持关键澄清、直接出稿和完整改写。
- 六类场景、三个模型的行为评测，包含独立盲评、负向对照和证据检查。
- 统一版本文件、发布流程，以及仅包含技能运行文件的可复现 ZIP 包和 SHA-256 摘要。

### Release status

- 此版本是现有提示词技能的源码基线，尚未接入支付宝收费 API，也未作为 Pay Skill 上架。
