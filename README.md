# RobotRegistry

面向 Python 机器人应用的强类型数据注册包。运行时零第三方依赖，支持 Python 3.10 及以上版本。

`ComponentType[T]` 描述一种组件，并与数据类 `T` 绑定；`ComponentRegistry` 保存不同类型的数据，使用组件类型推导准确的返回类型。数据类和组件类型由业务代码定义，框架不内置 `Position` 等机器人模型。

## 安装与运行

在项目根目录执行：

```bash
python -m pip install -e '.[dev]'
python -m example.basic
```

## 基本调用

```python
from dataclasses import dataclass
from typing import Final

from robot_registry import ComponentRegistry, ComponentType


@dataclass(frozen=True)
class Position:
    x: float
    y: float
    z: float


POSITION: Final[ComponentType[Position]] = ComponentType(Position)

robot = ComponentRegistry()
robot.reg(POSITION, Position(1.0, 2.0, 3.0))

position = robot.get(POSITION)  # 类型检查器推导为 Position
print(position.x)

robot.reg(POSITION, Position(4.0, 5.0, 6.0), replace=True)
assert robot.has(POSITION)
removed = robot.unregister(POSITION)  # 同样推导为 Position
```

`POSITION` 是组件类型对象，只需传入数据类。`POSITION.name` 自动取自 `Position.__name__`，结果是 `"Position"`，用于调试和报错，无需手动填写名称。请在公共模块中定义组件类型对象，然后在使用处导入同一个实例。

## 动态扩展

随时创建新的 `ComponentType`，即可注册新的业务数据，无需修改 `ComponentRegistry` 或维护字符串枚举：

```python
@dataclass(frozen=True)
class Battery:
    voltage: float


BATTERY: Final[ComponentType[Battery]] = ComponentType(Battery)
robot.reg(BATTERY, Battery(24.0))
battery = robot.get(BATTERY)  # Battery
```

`example/basic.py` 演示位置、速度、关节数据，以及在插件函数中动态创建电池类型键并注册数据。

## 类型保证与行为

- **静态检查**：`reg` 的组件类型和数据值共享泛型参数。`robot.reg(POSITION, Battery(24.0))` 会被 mypy 拒绝；`get(POSITION)` 的返回值是 `Position`。包内提供 `py.typed`，供使用方的类型检查器读取。
- **运行时检查**：即使调用方没有启用静态检查，错误的数据类也会触发 `TypeError`，不会写入或覆盖原值。校验使用 `isinstance`，接受子类；只检查外层数据类，不递归检查 dataclass 字段。`ComponentType` 的唯一参数需要是支持 `isinstance` 的运行时类，不能使用 `list[int]`、联合类型或普通 Protocol。
- **组件类型的身份**：组件类型对象不可变，按对象身份区分。两次创建的 `ComponentType(Position)` 是两个独立的组件类型对象，自动生成的名称都为 `"Position"`，但不会覆盖彼此的数据。名称不参与查找，同一数据类也不会被自动合并成唯一的组件类型对象。`ComponentType` 使用不变泛型，避免错误注册时将类型放宽成 `object`。参见 [Python 泛型规范](https://typing.python.org/en/latest/spec/generics.html)。
- **重复和缺失**：重复注册默认抛出 `KeyError`，使用 `replace=True` 显式更新。读取或移除不存在的键也抛出 `KeyError`，可先调用 `has` 判断。
- **实例隔离**：不同 `ComponentRegistry` 各自保存数据；值按引用保存。并发修改需要调用方自行同步。

## 验证与打包

```bash
python -m pytest
python -m mypy
ruff check .
python -m build
```

`tests/typing/invalid.py` 是故意写错的静态检查样例，默认 mypy 检查范围不包含它。测试会单独运行它，并检查错误注册、错误返回类型、字符串充当组件类型及泛型放宽这四种情况全部被拒绝。

## 文件结构

```text
src/robot_registry/
  component_type.py             # ComponentType[T]：组件类型及数据校验
  component_registry.py              # ComponentRegistry：动态注册和类型化读取
  py.typed            # 发布类型信息
example/
  models.py           # 示例业务数据类
  component_types.py             # 共享的组件类型
  basic.py            # 运行示例与插件扩展
tests/                # 运行时与静态类型检查测试
```
