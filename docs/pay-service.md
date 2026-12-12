# 支付宝 SkillPay 发布指南

Grill My Research 于 2026-11-03 在支付宝 SkillPay 上架，首发包为 `grill-my-research-0.1.0.zip`。[公开购买页](https://skillpay.alipay.com/user/product?merchantId=2088702084897672&productId=P0806000211847585)

商品采用 **¥9.90 一次买断**。支付宝 SkillPay 负责收款并向买家交付完整 Skill。安装后，买家可以在自己的 Agent 中永久使用所购版本，无需为每次生成提示词付费。

自 0.1.1 起，代码采用 Apache-2.0 开源。购买作为自愿支持，开源版与购买版使用同一套核心内容；免费使用无需购买，已有买家可继续永久使用所购版本，不额外承诺终身更新或专属服务。

SKU 核验客户端在 [fengclient/skills](https://github.com/fengclient/skills) 独立维护，与本商品分开。

## 商品文案同步

下一次更新支付宝商品时使用上述自愿支持说明，明确免费开源入口，避免暗示购买才能获得核心功能。仓库文案更新不代表支付宝商品后台已经同步。

## 更新已有商品

1. 按[版本与发布](releasing.md)构建并核对本次要发布的 ZIP。
2. 打开[支付宝 SkillPay 商品管理](https://skillpay.alipay.com/creator/products)，找到 Grill My Research（商品 ID `P0806000211847585`），选择「编辑商品信息」。
3. 上传本次构建的 ZIP，按新版本的实际能力更新描述。核对商品名称、买断制和 ¥9.90 价格后提交审核。
4. 等商品管理页显示「销售中」，再打开公开购买页核对名称、售卖模式和价格。README 中的购买链接始终指向买家看到的商品页。
