---
name: solid-principles
description: |
  基于 SOLID 面向对象设计原则的全流程技能框架，覆盖代码开发与代码审查阶段。
  提供实时设计指导、原则符合性评估标准和改进建议，确保架构设计决策、
  代码实现及功能开发严格遵循单一职责、开放-封闭、里氏替换、接口隔离和依赖反转原则。
  可扩展集成主流开发工具和代码审查系统。
trigger: |
  - 开始新的架构设计或模块设计时
  - 编写类、接口、抽象层的代码实现时
  - 提交代码审查（PR/MR）前进行自我审查
  - 执行代码审查（Code Review）时
  - 重构现有代码、消除代码异味时
  - 设计 API 接口、服务边界和模块依赖关系时
  - 用户说"检查 SOLID 符合性"、"SOLID 审查"、"solid check"
  - 输入 /solid-check 或 /solid-review
scope: project
---

# SOLID Principles — 代码开发与审查全流程技能框架

基于 [SOLID (面向对象设计)](https://zh.wikipedia.org/zh-cn/SOLID_(%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E8%AE%BE%E8%AE%A1)) 五项基本原则，构建可落地、可验证、可集成的技能框架。

> SOLID 是罗伯特·C·马丁在 21 世纪早期引入的记忆术首字母缩略字，指代了面向对象编程和面向对象设计的五个基本原则。当这些原则被一起应用时，它们使得开发者更容易维护和扩展软件系统。

---

## 目录

1. [原则概述](#1-原则概述)
2. [开发阶段实施细则](#2-开发阶段实施细则)
3. [审查阶段实施细则](#3-审查阶段实施细则)
4. [检查清单](#4-检查清单)
5. [自动化验证](#5-自动化验证)
6. [工具集成指南](#6-工具集成指南)
7. [实施文档与使用指南](#7-实施文档与使用指南)
8. [附录](#8-附录)

---

## 1. 原则概述

| 首字母 | 原则 | 核心概念 | 典型违规信号 |
|:------:|------|----------|-------------|
| **S** | **单一职责原则** (Single Responsibility Principle) | 对象应该仅具有一种单一功能，一个类只应有一个引起它变化的原因 | 类名含"Manager"/"Utils"/"Handler"；类方法超过 10 个；类职责难以用一句话描述 |
| **O** | **开放-封闭原则** (Open/Closed Principle) | 软件实体应对扩展开放，对修改封闭 | 修改已有类来添加新功能；大量 `if-else`/`switch` 分支判断类型；频繁修改基类 |
| **L** | **里氏替换原则** (Liskov Substitution Principle) | 程序中的对象应能在不改变程序正确性的前提下被子类替换 | 子类重写方法抛出未预期异常；子类违反父类前置/后置条件；`is-a` 关系无法通过 `instanceof` 测试 |
| **I** | **接口隔离原则** (Interface Segregation Principle) | 多个特定客户端接口要好于一个宽泛用途的接口 | 接口包含大量方法但实现类只需部分；实现类抛出 `UnsupportedOperationException`；接口名含"Large"/"General" |
| **D** | **依赖反转原则** (Dependency Inversion Principle) | 应依赖于抽象（接口）而不是具体实现 | 高层模块直接依赖低层模块；`new` 关键字散布在业务逻辑中；静态方法调用链 |

---

## 2. 开发阶段实施细则

### 2.1 单一职责原则 (SRP)

**实施规则**：
1. **类职责单一化**：每个类/模块只负责一个明确的业务维度，能用一句话描述其职责
2. **职责分离标准**：当类的方法涉及不同层次（UI/业务/数据）时，拆分为独立类
3. **变化原因分析**：如果一个类有多个可能变化的原因，必须拆分
4. **命名约束**：类名应直接反映其单一职责，避免模糊命名（如 `DataProcessor`、`Manager`）

**开发阶段自检**：
- [ ] 能否用一句话说清这个类的职责？
- [ ] 类中的方法是否都在服务于同一职责？
- [ ] 如果修改需求来自不同方向，是否会影响到同一个类？
- [ ] 是否将数据持久化、业务逻辑、UI 渲染混合在同一个类中？

**示例**：
```python
# 违反 SRP：一个类处理数据获取、验证、格式化和持久化
class UserService:
    def fetch_user(self, user_id): ...
    def validate_user(self, user): ...
    def format_user_response(self, user): ...
    def save_user(self, user): ...

# 符合 SRP：按职责拆分为三个独立类
class UserRepository:
    def find_by_id(self, user_id): ...
    def save(self, user): ...

class UserValidator:
    def validate(self, user): ...

class UserResponseFormatter:
    def format(self, user): ...
```

### 2.2 开放-封闭原则 (OCP)

**实施规则**：
1. **抽象基类/接口定义扩展点**：通过抽象类或接口定义可扩展的行为契约
2. **策略模式优先**：对行为变化使用策略模式，对结构变化使用模板方法模式
3. **禁止修改已有代码**：新增功能时，不修改已测试通过的类，只新增子类或实现类
4. **扩展点文档化**：所有设计为可扩展的接口必须明确标注扩展方式和契约

**开发阶段自检**：
- [ ] 新增功能时，是否可以不修改已有代码而通过新增类实现？
- [ ] 是否使用了 `if-else` 或 `switch` 根据类型或状态进行分支判断？
- [ ] 是否针对抽象（接口/抽象类）编程，而非具体实现？
- [ ] 扩展点是否有清晰的文档说明如何扩展？

**示例**：
```python
# 违反 OCP：添加新形状需要修改 AreaCalculator
class AreaCalculator:
    def calculate(self, shape):
        if shape.type == "circle":
            return 3.14 * shape.radius ** 2
        elif shape.type == "rectangle":
            return shape.width * shape.height

# 符合 OCP：通过多态扩展，无需修改已有代码
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Circle(Shape):
    def area(self):
        return 3.14 * self.radius ** 2

class Rectangle(Shape):
    def area(self):
        return self.width * self.height

class AreaCalculator:
    def calculate(self, shape: Shape):
        return shape.area()
```

### 2.3 里氏替换原则 (LSP)

**实施规则**：
1. **前置条件不能强化**：子类方法的前置条件（参数约束）不能比父类更严格
2. **后置条件不能弱化**：子类方法的后置条件（返回值、状态）不能比父类更弱
3. **不变量必须保持**：父类的不变量（类约束）在子类中必须保持
4. **异常类型不能扩大**：子类方法抛出的异常类型不能比父类声明的更宽泛
5. **契约式设计**：使用契约式设计明确类的前置/后置条件和不变量

**开发阶段自检**：
- [ ] 子类是否完全遵守父类的接口契约（参数、返回值、异常）？
- [ ] 子类能否完全替代父类而不改变程序的正确性？
- [ ] 是否存在子类抛出父类未声明的异常？
- [ ] 是否使用了 `instanceof` 或类型判断来区分不同子类？
- [ ] 是否违背了"is-a"关系（如将 `Square` 继承自 `Rectangle`）？

**示例**：
```python
# 违反 LSP：Square 继承 Rectangle 改变了行为
class Rectangle:
    def set_width(self, w): self.width = w
    def set_height(self, h): self.height = h
    def area(self): return self.width * self.height

class Square(Rectangle):
    def set_width(self, w):
        self.width = w
        self.height = w  # 违反：改变了后置条件
    def set_height(self, h):
        self.height = h
        self.width = h   # 违反：改变了后置条件

# 符合 LSP：使用抽象基类，各自独立实现
class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Rectangle(Shape):
    def __init__(self, w, h): self.width, self.height = w, h
    def area(self): return self.width * self.height

class Square(Shape):
    def __init__(self, side): self.side = side
    def area(self): return self.side ** 2
```

### 2.4 接口隔离原则 (ISP)

**实施规则**：
1. **接口最小化**：接口只包含客户端真正需要的方法
2. **角色接口**：按客户端角色（调用者视角）设计接口，而非按实现者视角
3. **拆分臃肿接口**：当接口超过 5 个方法时，评估是否可以拆分为更小的接口
4. **避免"胖接口"**：不应出现实现类必须实现不相关方法的情况

**开发阶段自检**：
- [ ] 接口中的每个方法是否都被所有实现类真正需要？
- [ ] 是否存在实现类抛出 `UnsupportedOperationException` 或 `NotImplementedError`？
- [ ] 接口是否超过 5 个方法？是否需要拆分？
- [ ] 是否可以根据不同的调用方将接口拆分为多个角色接口？

**示例**：
```python
# 违反 ISP：一个臃肿接口要求所有实现类实现所有方法
class Worker(ABC):
    @abstractmethod
    def work(self): ...
    @abstractmethod
    def eat(self): ...
    @abstractmethod
    def sleep(self): ...

class Robot(Worker):
    def work(self): ...
    def eat(self): raise NotImplementedError  # 机器人不需要吃饭
    def sleep(self): raise NotImplementedError  # 机器人不需要睡觉

# 符合 ISP：按角色拆分为多个小接口
class Workable(ABC):
    @abstractmethod
    def work(self): ...

class Eatable(ABC):
    @abstractmethod
    def eat(self): ...

class Sleepable(ABC):
    @abstractmethod
    def sleep(self): ...

class Human(Workable, Eatable, Sleepable):
    def work(self): ...
    def eat(self): ...
    def sleep(self): ...

class Robot(Workable):
    def work(self): ...
```

### 2.5 依赖反转原则 (DIP)

**实施规则**：
1. **高层模块不依赖低层模块**：两者都应依赖抽象
2. **抽象不依赖细节**：细节（具体实现）应依赖抽象
3. **依赖注入**：使用构造函数注入、Setter 注入或参数注入传递依赖
4. **服务定位器规避**：避免使用服务定位器模式，优先使用显式依赖注入

**开发阶段自检**：
- [ ] 高层模块是否直接依赖于低层模块的具体类？
- [ ] 是否在业务逻辑中直接使用 `new` 创建具体依赖对象？
- [ ] 依赖是否通过构造函数/方法参数注入，而非在类内部创建？
- [ ] 是否依赖于抽象接口而非具体实现？
- [ ] 是否可以使用依赖注入容器管理依赖关系？

**示例**：
```python
# 违反 DIP：高层模块直接依赖低层具体实现
class MySQLDatabase:
    def save(self, data): ...

class UserService:
    def __init__(self):
        self.db = MySQLDatabase()  # 直接依赖具体实现

# 符合 DIP：依赖抽象接口，通过依赖注入传递
class Database(ABC):
    @abstractmethod
    def save(self, data): ...

class MySQLDatabase(Database):
    def save(self, data): ...

class PostgreSQLDatabase(Database):
    def save(self, data): ...

class UserService:
    def __init__(self, db: Database):  # 依赖注入
        self.db = db  # 依赖于抽象
```

---

## 3. 审查阶段实施细则

### 3.1 审查流程

```
PR/MR 提交 → 自动 SOLID 扫描 → 人工审查 → 评分 → 改进建议 → 迭代
     │             │                │        │         │
     │         [工具自动]         [人工]   [评分表]  [整改]
     ▼             ▼                ▼        ▼         ▼
  触发审查   检测明显违规      逐条评估   输出评分   提交改进
```

### 3.2 审查评分标准

| 原则 | 权重 | 满分 | 扣分项 |
|:----:|:----:|:----:|--------|
| SRP | 20% | 20 | 类职责过多(-5/个)、模糊命名(-3)、混合层次(-5) |
| OCP | 20% | 20 | 类型分支判断(-5/处)、修改已有代码(-5)、未面向抽象(-3) |
| LSP | 20% | 20 | 违反子类型替换(-5/处)、异常违规(-5)、instanceof 判断(-3) |
| ISP | 20% | 20 | 胖接口(-5)、未实现方法(-5/个)、接口方法>5(-2) |
| DIP | 20% | 20 | 直接依赖具体类(-5/处)、内部new(-3)、未使用DI(-3) |
| **总分** | **100%** | **100** | **≥80 通过，60-79 需改进，<60 拒绝** |

### 3.3 审查报告模板

```markdown
## SOLID 审查报告

**PR/MR**: #<number> | **审查时间**: <date> | **审查人**: <reviewer>

| 原则 | 得分 | 严重违规 | 轻微违规 | 评估 |
|:----:|:----:|:--------:|:--------:|:----:|
| SRP  | 18   | 0        | 1        | ✅ 通过 |
| OCP  | 15   | 1        | 1        | ⚠️ 需改进 |
| LSP  | 20   | 0        | 0        | ✅ 优秀 |
| ISP  | 20   | 0        | 0        | ✅ 优秀 |
| DIP  | 12   | 1        | 2        | ❌ 需整改 |
| **总分** | **85** | **2** | **4** | **✅ 通过** |

### 违规详情

1. **[OCP] 类型分支判断**: `src/services/NotificationService.java:42` 使用 `switch(type)` 判断通知类型，建议使用策略模式
2. **[DIP] 直接依赖具体类**: `src/controllers/OrderController.java:15` 直接 `new OrderService()`，建议通过构造函数注入
3. [DIP] 未使用接口抽象: `src/controllers/OrderController.java` 依赖 `OrderService` 类而非接口

### 改进建议

1. 将 `NotificationService` 中的 `switch` 分支替换为 `NotificationStrategy` 接口的多态实现
2. 为 `OrderService` 提取接口 `IOrderService`，通过依赖注入传递
3. `OrderController` 使用构造函数注入替代内部 `new`

### 整体评估

代码整体符合 SOLID 原则，建议在 OCP 和 DIP 方面进行改进后合并。
```

---

## 4. 检查清单

参见 [solid_checklist.md](solid_checklist.md) 获取完整检查清单。

---

## 5. 自动化验证

### 5.1 验证脚本

参见 [solid_validator.py](solid_validator.py) 获取自动化验证脚本。

### 5.2 使用方法

```bash
# 检查单个文件
python3 .agents/skills/solid-principles/solid_validator.py check <file_path>

# 检查整个目录
python3 .agents/skills/solid-principles/solid_validator.py scan <directory_path>

# 生成审查报告
python3 .agents/skills/solid-principles/solid_validator.py report <directory_path> --output report.md

# CI 模式（退出码反映违规数量）
python3 .agents/skills/solid-principles/solid_validator.py ci <directory_path>
```

### 5.3 检测规则

| 规则 ID | 原则 | 检测内容 | 严重级别 |
|:-------:|:----:|----------|:--------:|
| SRP-01 | SRP | 类方法数量超过阈值（默认 10） | WARN |
| SRP-02 | SRP | 类名包含模糊词（Manager/Utils/Helper/Processor/Handler） | WARN |
| SRP-03 | SRP | 类同时涉及多个职责层次（如混合 UI 和业务逻辑） | ERROR |
| OCP-01 | OCP | 存在类型分支判断（`if type ==` / `switch(type)` 等模式） | ERROR |
| OCP-02 | OCP | 类方法中使用 `isinstance` 或 `type()` 判断对象类型 | WARN |
| LSP-01 | LSP | 子类方法抛出未在父类中声明的异常 | ERROR |
| LSP-02 | LSP | 子类改变父类方法的行为契约 | ERROR |
| ISP-01 | ISP | 接口方法数超过阈值（默认 5） | WARN |
| ISP-02 | ISP | 实现类存在 `NotImplementedError` 或 `UnsupportedOperationException` | ERROR |
| DIP-01 | DIP | 高层模块直接依赖具体低层实现类 | ERROR |
| DIP-02 | DIP | 业务逻辑中使用 `new` 创建具体依赖 | WARN |
| DIP-03 | DIP | 未使用抽象类型作为方法参数或属性的类型注解 | WARN |

---

## 6. 工具集成指南

### 6.1 Git 预提交钩子

在 `.husky/pre-commit` 或 `.git/hooks/pre-commit` 中添加：

```bash
#!/bin/sh
# SOLID 原则预提交检查
STAGED_FILES=$(git diff --cached --name-only --diff-filter=ACM | grep -E '\.(py|java|ts|js|swift)$')
if [ -n "$STAGED_FILES" ]; then
    echo "🔍 运行 SOLID 原则检查..."
    python3 .agents/skills/solid-principles/solid_validator.py ci $STAGED_FILES
    if [ $? -ne 0 ]; then
        echo "❌ SOLID 原则检查未通过，请修复后重新提交"
        exit 1
    fi
fi
```

### 6.2 GitHub Actions CI 集成

创建 `.github/workflows/solid-check.yml`：

```yaml
name: SOLID Principles Check
on: [pull_request]
jobs:
  solid-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run SOLID Validator
        run: |
          python3 .agents/skills/solid-principles/solid_validator.py ci . \
            --exclude "tests/*,node_modules/*,venv/*"
      - name: Generate SOLID Report
        run: |
          python3 .agents/skills/solid-principles/solid_validator.py report . \
            --output solid-report.md
      - name: Comment PR
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const report = fs.readFileSync('solid-report.md', 'utf8');
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: report
            });
```

### 6.3 VS Code 任务配置

在 `.vscode/tasks.json` 中添加：

```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "SOLID Check Current File",
            "type": "shell",
            "command": "python3 .agents/skills/solid-principles/solid_validator.py check ${file}",
            "problemMatcher": []
        },
        {
            "label": "SOLID Scan Project",
            "type": "shell",
            "command": "python3 .agents/skills/solid-principles/solid_validator.py scan ${workspaceFolder}",
            "problemMatcher": []
        }
    ]
}
```

### 6.4 代码审查系统集成

**GitHub 端**：
- 通过 GitHub Actions 自动在 PR 评论中生成 SOLID 审查报告
- 添加 `solid-review` 标签用于标记需要 SOLID 审查的 PR

**GitLab 端**：
- 通过 `.gitlab-ci.yml` 集成 SOLID 验证作业
- 在 MR 评论区输出 SOLID 审查结果

**Bitbucket 端**：
- 通过 Bitbucket Pipelines 集成
- 使用 Code Insights API 报告 SOLID 检测结果

---

## 7. 实施文档与使用指南

### 7.1 团队推行路线图

| 阶段 | 时间 | 活动 | 交付物 |
|:----:|:----:|------|--------|
| Phase 1 | 第 1 周 | 团队培训：SOLID 原则工作坊 | 培训材料、示例代码 |
| Phase 2 | 第 2 周 | 配置自动化工具链 | 集成 CI、预提交钩子 |
| Phase 3 | 第 3-4 周 | 试行阶段：对新增代码执行 SOLID 审查 | 审查报告、改进记录 |
| Phase 4 | 第 5-6 周 | 全面推行：对存量代码进行渐进式重构 | 重构计划、技术债务清单 |
| Phase 5 | 持续 | 定期复盘、指标追踪、持续改进 | SOLID 合规度趋势报告 |

### 7.2 角色与职责

| 角色 | 职责 |
|:----:|------|
| **架构师** | 定义模块边界的 SOLID 合规标准；审查跨模块接口设计 |
| **开发者** | 开发阶段自检 SOLID 符合性；使用验证工具扫描代码 |
| **审查者** | 审查时逐条评估 SOLID 符合性；填写审查报告模板 |
| **QA** | 验证 SOLID 违规修复的有效性；追踪 SOLID 合规度趋势 |
| **技术经理** | 追踪 SOLID 合规度指标；推动技术债务清理 |

### 7.3 常见反模式与修复对照

| 反模式 | 违反原则 | 修复方案 |
|--------|:--------:|----------|
| 上帝类（God Class） | SRP | 按职责拆分为多个类，运用外观模式统一入口 |
| 类型枚举+分支判断 | OCP | 运用策略模式，用多态替代条件分支 |
| 继承关系不当 | LSP | 使用组合替代继承，或提取更抽象的基类 |
| 胖接口 | ISP | 拆分为多个角色接口，使用接口继承组合 |
| 硬编码依赖 | DIP | 引入抽象接口，使用依赖注入容器 |
| 静态方法调用链 | DIP | 将静态方法转换为实例方法，通过接口注入 |
| 数据类+行为类分离 | SRP | 将行为移至数据类，或使用访问者模式 |
| 多层继承链 | LSP/ISP | 优先使用组合，限制继承深度 ≤ 3 |

### 7.4 分级响应策略

| 违规级别 | 定义 | 响应 |
|:--------:|------|------|
| **CRITICAL** | 违反 LSP 或 DIP 导致系统架构缺陷 | 必须修复，阻止合并 |
| **ERROR** | 违反 SRP 或 OCP 导致可维护性严重下降 | 建议修复，评估后决定 |
| **WARN** | 轻微违反 ISP 或命名不规范 | 记录为技术债务，择机改进 |
| **INFO** | 潜在改进空间，但当前不构成违规 | 列入持续改进清单 |

### 7.5 持续改进

- **月度评审**：每月汇总 SOLID 审查数据，分析趋势
- **技术债务会议**：每季度召开技术债务会议，确定重构优先级
- **知识沉淀**：将典型违规案例整理为团队知识库
- **工具优化**：根据实际使用反馈，持续优化验证规则和阈值

---

## 8. 附录

### 8.1 参考资源

- [SOLID (面向对象设计) - Wikipedia](https://zh.wikipedia.org/zh-cn/SOLID_(%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E8%AE%BE%E8%AE%A1))
- [Design Principles and Design Patterns - Robert C. Martin](http://www.objectmentor.com/resources/articles/Principles_and_Patterns.pdf)
- [GRASP (面向对象设计)](https://zh.wikipedia.org/wiki/GRASP_(%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E8%AE%BE%E8%AE%A1))
- [敏捷软件开发](https://zh.wikipedia.org/wiki/%E6%95%8F%E6%8D%B7%E8%BD%AF%E4%BB%B6%E5%BC%80%E5%8F%91)

### 8.2 术语表

| 术语 | 说明 |
|:----:|------|
| 抽象 (Abstraction) | 接口、抽象类或协议，定义行为契约而不包含具体实现 |
| 依赖注入 (DI) | 通过构造函数、Setter 或参数将依赖传递给使用者的模式 |
| 多态 (Polymorphism) | 同一接口的不同实现表现出不同行为的能力 |
| 契约式设计 (DbC) | 通过前置条件、后置条件和不变量定义模块间契约 |
| 组合优于继承 | 优先使用组合（has-a）而非继承（is-a）来复用行为 |
| 代码异味 (Code Smell) | 代码中暗示潜在问题的表面特征 |