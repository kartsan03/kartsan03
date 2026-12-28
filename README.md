# Tymur

I compare what a tool reports with what actually happened, mostly in LLM SDKs and on Solana. When the two disagree, I send the fix upstream.

**[wiretruth](https://github.com/kartsan03/wiretruth)**: your model ran out of tokens. Did your SDK tell you? The same recorded response goes through six SDKs, and [the results](https://kartsan03.github.io/wiretruth/) show which ones pass the reason on.

**[solana-sort-key-and-clock](https://github.com/kartsan03/solana-sort-key-and-clock)**: I sent my own transactions to 16 Solana validators to see how each one sorts a block. 1st place in Superteam Ukraine's [Inside the Block](https://superteam.fun/earn/listing/inside-the-block-how-solana-validators-order-transactions).

Selected upstream fixes (100+ merged PRs):

- [Semantica #2116](https://github.com/semantica-agi/semantica/pull/2116): Euclidean search gave the exact match the lowest score.
- [TanStack AI #1548](https://github.com/TanStack/ai/pull/1548): five adapters hid the token limit behind a JSON error or a half-finished object.
- [FastMCP #484](https://github.com/punkpeye/fastmcp/pull/484): a cancelled tool call kept sending notifications.
