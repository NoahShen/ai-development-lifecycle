# 核心 Entity 设计

- 状态：DRAFT / CANDIDATE / BASELINE
- 上游：模块详细设计版本

## 实体关系

```mermaid
classDiagram
    class EntityA {
        +string id
        +string status
        +datetime created_at
    }
    class EntityB {
        +string id
        +string entity_a_id
        +int quantity
    }
    EntityA "1" --> "0..*" EntityB : 关系说明
```

## Entity A

- 身份与唯一性：
- 属性及可变性：
- 生命周期与终态：
- 不变量：
- 模块写入权：
- 与其他 Entity 的一致性：

## 跨 Entity 不变量

逐项说明由数据库、事务、测试或对账中的哪几层共同保证。

## 明确不建立的实体

说明避免额外实体或状态的理由。

## 交给表设计的要求

唯一约束、检查约束、关系、查询索引、迁移和恢复要求。
