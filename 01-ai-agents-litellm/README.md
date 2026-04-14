# 02-agent-loop.py: Agent Loop 还是 ReAct

## 结论

`02-agent-loop.py` 首先属于 `Agent Loop`。

更具体地说，它是一个 `Tool-Calling Agent Loop`:

- 模型先接收用户输入和历史消息
- 模型决定是直接回答，还是发起工具调用
- 程序执行工具
- 工具结果被写回消息历史
- 模型再次基于新上下文继续判断下一步
- 一直循环到模型不再请求工具，输出最终答案

如果从思想上分类，这个实现也可以说是 `ReAct 风格` 的一种现代变体。

## 为什么它是 Agent Loop

判断一个程序是不是 `Agent Loop`，核心看控制流是不是这种结构：

1. 调一次模型
2. 看模型是否还要继续行动
3. 如果要行动，就执行动作
4. 把动作结果反馈给模型
5. 重复，直到任务结束

`02-agent-loop.py` 正好符合这个模式。

关键代码在 `Agent.run()` 里：

```python
for _ in range(self.max_iterations):
    response = completion(...)
    message = response.choices[0].message

    if not hasattr(message, "tool_calls") or not message.tool_calls:
        return message.content

    self.messages.append(message.model_dump())

    for tool_call in message.tool_calls:
        result = self._execute_tool(...)
        self.messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": tool_name,
                "content": result,
            }
        )
```

这里的关键特征是：

- 有显式循环：`for _ in range(self.max_iterations)`
- 每轮都会重新调用模型
- 模型可以决定调用工具
- 工具执行结果会回到 `messages`
- 直到模型不再继续调用工具才结束

只要有这种“模型判断 -> 行动 -> 观察结果 -> 再判断”的闭环，就可以归为 `Agent Loop`。

## 它和 ReAct 的关系

`ReAct` 这个词通常表示一种更具体的方法论：

- `Reason`
- `Act`
- `Observe`

也就是：

- 先推理当前应该做什么
- 再执行动作
- 观察动作结果
- 基于结果继续推理

这个文件的行为和 ReAct 的核心思想是接近的，因为它也在做：

- 决定下一步
- 调工具执行
- 读取工具结果
- 继续决策

所以说它是 `ReAct 风格` 没问题。

但更严格一点说，它不是论文式、显式输出 `Thought / Action / Observation` 的经典 ReAct 模板，而是现代 LLM API 中更常见的 `function calling + loop` 写法。

因此更准确的命名顺序通常是：

1. `Agent Loop`
2. `Tool-Calling Agent`
3. `ReAct-like` 或 `ReAct 风格`

## 怎么区分

可以用下面这个简单标准：

### 1. 如果只有一次模型调用

那通常不是 `Agent Loop`，而是普通的单轮调用。

例如：

- 用户提问
- 模型直接回答
- 程序结束

### 2. 如果模型会反复调用，直到任务完成

那就是 `Agent Loop`。

不管中间是：

- 调工具
- 读文件
- 执行命令
- 搜索信息

只要程序把结果回传给模型并继续下一轮，就是 loop。

### 3. 如果 loop 体现了“推理 -> 行动 -> 观察”

那可以进一步说它是 `ReAct 风格`。

### 4. 如果程序显式输出 Thought / Action / Observation 模板

那就更接近经典 ReAct。

而 `02-agent-loop.py` 没有强制模型按这个文本模板输出，它主要依赖工具调用接口，所以它更像：

- `Agent Loop` 的实现
- 带有 `ReAct` 思想
- 但不是最原始的 ReAct 提示词模板

## 一句话判断这个文件

`02-agent-loop.py` 是一个基于 LiteLLM 的 `Tool-Calling Agent Loop`，在方法论上接近 `ReAct`，但实现形式是现代函数调用式 agent，而不是经典的显式 Thought/Action/Observation 模板。
