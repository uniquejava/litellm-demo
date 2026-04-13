## LiteLLM Demo

![](./screenshots/litellm.png)


## Up & Running
文档: https://docs.litellm.ai/docs/proxy/docker_quick_start

```shell
$ cd litellm-server
$ curl -O https://raw.githubusercontent.com/BerriAI/litellm/main/docker-compose.yml

从0开始搭建见obsidian笔记: AI/LiteLLM/02 LiteLLM初次研究 (docker compose版本)
...
$ docker compose up

$ docker stats
CONTAINER ID   NAME                          CPU %     MEM USAGE / LIMIT     MEM %     NET I/O           BLOCK I/O        PIDS
c1efaa5132ed   litellm-server-litellm-1      0.39%     565.3MiB / 31.29GiB   1.76%     414kB / 81.7kB    0B / 365kB       20
78d3c84c3823   litellm_db                    0.04%     28.56MiB / 31.29GiB   0.09%     63.7kB / 322kB    20.5kB / 414kB   9
49c8042d31f5   litellm-server-prometheus-1   0.00%     33.26MiB / 31.29GiB   0.10%     2.37kB / 1.62kB   0B / 8.19kB      11
...
```

## Daily routine

Start services:

```bash
cd litellm-demo/litellm-server
keys && docker compose up -d
```

Stop services:

```bash
docker compose down
```

Login Admin UI:

- URL: `http://127.0.0.1:4000/ui/`
- Username: `admin`
- Password: `sk-1234`

Test chat completion:

```bash
curl -s http://127.0.0.1:4000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-1234" \
  -d '{
    "model":"qwen2.5-3b",
    "messages":[{"role":"user","content":"你好，返回ok"}]
  }'
```

回答

```json
{
  "id": "chatcmpl-3b9dc09b-2d22-43c9-988b-02c04a9fe3ff",
  "created": 1776102959,
  "model": "qwen2.5-3b",
  "object": "chat.completion",
  "choices": [
    {
      "finish_reason": "stop",
      "index": 0,
      "message": {
        "content": "好的，我已经收到了。你有什么可以帮助你的任务吗？无论是提供信息、解决问题还是聊天解闷，我都在这里帮助你！",
        "role": "assistant"
      }
    }
  ],
  "usage": { "completion_tokens": 29, "prompt_tokens": 37, "total_tokens": 66 }
}

```