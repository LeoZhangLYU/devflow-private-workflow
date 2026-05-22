# 7.1 泳道图（按角色分工）

```mermaid
---
config:
  sankey:
    showValues: false
---
flowchart TD
    subgraph PA["产品 / 架构师"]
        A0["1.0 创建 Constitution"]
        A1["1.1 创建 Architecture 文件"]
        A3["1.3 修订 Architecture 文件"]
        B1["2.1 需求探索与设计"]
        C1["设计变更流程\n(06-api-contract.md)"]
        B10["2.10 PR 合并"]
    end

    subgraph DEV["开发者"]
        A2["1.2 规格覆盖分析"]
        A4["1.4 生成基准测试套件（RED）"]
        A5["1.5 搭建测试基础设施"]
        A6["1.6 版本控制策略与 CI 门禁"]
        B2["2.2 实现计划编写"]
        B3["2.3 创建 PR（draft）"]
        B4["2.4 生成验收测试（RED）"]
        B5["2.5 编码实现"]
        B6["2.6 规格合规审查"]
        B8["2.8 白盒测试"]
    end

    subgraph REV["架构师（审查）"]
        B7["2.7 代码质量审查"]
        B5R["架构师 APPROVED"]
    end

    subgraph CICD["CI / CD"]
        B5C["CI 门禁自动检查"]
        B9["2.9 范围限定黑盒回归"]
        M1["里程碑：全量黑盒测试"]
        M2["发布：staging 验证 → 打 tag → 部署"]
    end

    A0 --> A1
    A1 --> A2
    A2 -->|发现缺陷| A3
    A3 --> A2
    A2 -->|无重大问题| A4
    A4 --> A5
    A5 --> A6
    A6 --> B1
    B1 --> B2
    B1 -->|涉及 Architecture 变更| C1
    C1 --> B2
    B2 --> B3
    B3 --> B4
    B4 --> B5
    B5 --> B5C
    B5 --> B6
    B6 --> B7
    B7 --> B8
    B8 --> B9
    B9 --> B5R
    B5C -->|全部通过| B5R
    B5R -->|所有门槛满足| B10
    B10 -->|下一个需求| B1
    B10 -->|里程碑边界| M1
    M1 --> M2
```
