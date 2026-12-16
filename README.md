# Tymur

I fix bugs in LLM libraries, inference servers and agent frameworks, build data pipelines, and ship small Solana apps. Most of the bugs I fix are the same bug: one layer reports something other than what the layer under it did.

Upstream so far: **<!-- total starts -->121 merged pull requests in 17 projects<!-- total ends -->**, among them GitHub's Spec Kit, Docling, Semantica, txtai and Xinference. My study of how Solana validators order transactions took **1st place** in Superteam Ukraine's [Inside the Block](https://superteam.fun/earn/listing/inside-the-block-how-solana-validators-order-transactions) research bounty.

[cryptobebra.xyz](https://cryptobebra.xyz) · [X](https://x.com/CryptoBebra) · UA / RU / EN

## Now

[**wiretruth**](https://github.com/kartsan03/wiretruth): your model ran out of tokens. Did your SDK tell you? wiretruth replays recorded provider responses through LiteLLM, any-llm, pydantic-ai, the OpenAI Python SDK and the Vercel AI SDK, and checks what each one reports against what the provider actually sent. [Results matrix](https://kartsan03.github.io/wiretruth/) · `pip install wiretruth`

## Upstream

<table><tr><td valign="top" width="50%">

### Recently merged
<!-- recent starts -->
[semantica-agi/semantica#2314](https://github.com/semantica-agi/semantica/pull/2314): Treat long inline content as content, not a file path - 2026-12-10

[semantica-agi/semantica#2315](https://github.com/semantica-agi/semantica/pull/2315): Apply merge_strategy to relationships in integrate_with_extracted - 2026-12-10

[semantica-agi/semantica#2266](https://github.com/semantica-agi/semantica/pull/2266): Widen filtered hybrid search until k results match - 2026-12-10

[xorbitsai/inference#6324](https://github.com/xorbitsai/inference/pull/6324): Roll back a failed catalog reload in the same actor-loop turn - 2026-12-05

[punkpeye/fastmcp#605](https://github.com/punkpeye/fastmcp/pull/605): Advertise the parsed side of Zod 3 and Standard JSON Schema output schemas - 2026-12-04

[docling-project/docling#5683](https://github.com/docling-project/docling/pull/5683): Keep every level of multi-level chart categories - 2026-12-04
<!-- recent ends -->

[All merged PRs](https://github.com/search?q=author%3Akartsan03+is%3Apr+is%3Amerged+-user%3Akartsan03&type=pullrequests)
</td><td valign="top" width="50%">

### By project
<!-- projects starts -->
| Project | Stars | Merged |
| --- | --: | --: |
| [semantica-agi/semantica](https://github.com/semantica-agi/semantica) | 15k | [27](https://github.com/semantica-agi/semantica/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |
| [xorbitsai/inference](https://github.com/xorbitsai/inference) | 9.7k | [23](https://github.com/xorbitsai/inference/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |
| [github/spec-kit](https://github.com/github/spec-kit) | 156k | [22](https://github.com/github/spec-kit/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |
| [punkpeye/fastmcp](https://github.com/punkpeye/fastmcp) | 3.3k | [18](https://github.com/punkpeye/fastmcp/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |
| [docling-project/docling](https://github.com/docling-project/docling) | 72k | [6](https://github.com/docling-project/docling/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |
| [neuml/txtai](https://github.com/neuml/txtai) | 14k | [5](https://github.com/neuml/txtai/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |
| [facebookincubator/muse-gadget-sdk](https://github.com/facebookincubator/muse-gadget-sdk) | 3.2k | [4](https://github.com/facebookincubator/muse-gadget-sdk/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |
| [embabel/embabel-agent](https://github.com/embabel/embabel-agent) | 4.6k | [3](https://github.com/embabel/embabel-agent/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) |

Also [ollaya-dev/ollaya](https://github.com/ollaya-dev/ollaya/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (3), [michaelhly/solana-py](https://github.com/michaelhly/solana-py/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (2), [mozilla-ai/any-llm](https://github.com/mozilla-ai/any-llm/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (2), [haydenbleasel/files-sdk](https://github.com/haydenbleasel/files-sdk/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (1), [jonigl/mcp-client-for-ollama](https://github.com/jonigl/mcp-client-for-ollama/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (1), [kevinheavey/solders](https://github.com/kevinheavey/solders/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (1), [rekog-labs/MCP-Nest](https://github.com/rekog-labs/MCP-Nest/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (1), [TanStack/ai](https://github.com/TanStack/ai/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (1), [xorbitsai/xllamacpp-legacy](https://github.com/xorbitsai/xllamacpp-legacy/pulls?q=is%3Apr+author%3Akartsan03+is%3Amerged) (1).
<!-- projects ends -->
</td></tr></table>

A few I liked:

- **Semantica**: Euclidean search in Qdrant and Pinecone gave the exact match the lowest score and the farthest vector the highest. [#2116](https://github.com/semantica-agi/semantica/pull/2116)
- **TanStack AI**: when structured output hit the token limit, the Anthropic, Bedrock, Gemini, Mistral and Ollama adapters threw a JSON parse error or returned the partial object as valid data. They now report the truncation. [#1548](https://github.com/TanStack/ai/pull/1548)
- **Xinference**: `temperature: 0` on Gemma 3, Gemma 4, GLM-4V and MiniCPM-V 4.6 failed inside the generation thread, where the request never saw the error. They now decode greedily. [#5727](https://github.com/xorbitsai/inference/pull/5727)
- **FastMCP**: a cancelled tool call kept sending progress, stream and log notifications to the client, and kept its timers running. [#484](https://github.com/punkpeye/fastmcp/pull/484)
- **Spec Kit**: `and` / `or` in workflow conditions evaluated both sides, so a guard could not protect the expression after it. [#4923](https://github.com/github/spec-kit/pull/4923)
- **Docling**: multi-level chart categories (region > channel) came out empty from Word and Excel and lost their outer level in PowerPoint. [#5683](https://github.com/docling-project/docling/pull/5683)

## Projects

**LLM tooling**

- [ai-quality-gate](https://github.com/kartsan03/ai-quality-gate): offline checks for recorded LLM output (schema, grounding, snapshots) that fail CI with an exit code and never call a model. `pip install aiqg`
- [actgate](https://github.com/kartsan03/actgate): an MCP proxy that holds an agent's tool calls until a person approves them, and writes each decision to a hash-chained ledger. `pip install actgate`

**Solana**

- [solana-sort-key-and-clock](https://github.com/kartsan03/solana-sort-key-and-clock): which rule 16 mainnet validators use to order transactions in a block, measured with my own probe transactions. Raw data and a one-command reproduction. 1st place, Inside the Block.
- [Underlay](https://github.com/kartsan03/underlay): the tokens of one stock on Solana, side by side: which one you can actually sell, how much, and what its issuer can do to your balance. [Live](https://underlay.cryptobebra.xyz)
- [PriceRoot](https://github.com/kartsan03/priceroot): checks an agent's price quote against Solana trades and returns a verifiable price or a reason to decline. [Live](https://priceroot.cryptobebra.xyz)
- [Covered](https://github.com/kartsan03/covered): tests whether a wallet could cover a bill through past drawdowns and previews one protective swap. [Live](https://covered.cryptobebra.xyz)
- [Copycat Census](https://github.com/kartsan03/copycat-census): compares Solana token mints with the CoinGecko registry and publishes daily evidence with on-chain receipts. [Live](https://copycat.cryptobebra.xyz)
- [Exact](https://github.com/kartsan03/exact): Android bill splitting on Solana. Pay with a token you hold and check that the recipient got the exact USDC amount. [Live](https://exact.cryptobebra.xyz)
- [StableInvoice](https://github.com/kartsan03/StableInvoice): USDC escrow invoices. The client funds a vault up front, and the payment goes out in one sum once every milestone is accepted.

**Data**

- [djinni-market-etl](https://github.com/kartsan03/djinni-market-etl): Djinni job postings in PostgreSQL, one observation per posting per run, so time to close and reopens can be counted. [Analysis recipes](https://github.com/kartsan03/djinni-market-etl/blob/main/docs/analysis.md)

<sub>The upstream numbers and lists refresh every day from the GitHub API ([build_readme.py](build_readme.py)). Last change: <!-- updated starts -->16 December 2026<!-- updated ends -->.</sub>
