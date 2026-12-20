# 表与持久化设计

- 状态：DRAFT / CANDIDATE / BASELINE
- 上游：Entity 设计版本
- 数据库与版本假设：

## 总体约定

标识、时间、数值精度、NULL、字符集和迁移约定。

## ER 图

```mermaid
erDiagram
    entity_a ||--o{ entity_b : "entity_a_id"
    entity_a {
        TEXT id PK
        TEXT status
        TEXT created_at
    }
    entity_b {
        TEXT id PK
        TEXT entity_a_id FK
        INTEGER quantity
    }
```

## 表与字段

逐表写主键、外键、必填、默认值、精度和业务含义。

## 唯一与检查约束

写出希望数据库实际拒绝的非法数据，不只写“应用保证”。

## 索引与查询

按真实查询和对账路径设计，说明选择性或待实测假设。

## 并发与事务落法

写清锁、条件更新、隔离、重试、最终事实检查与恢复。

## 数据库无法独立保证的不变量

列出由同事务、集成测试和对账补足的部分。

## 迁移、备份与恢复

版本、兼容窗口、备份、恢复验证、回滚或向前修复边界。

## 验收场景

- **DB-01：**非法数据、重复、并发或恢复场景及预期结果。
