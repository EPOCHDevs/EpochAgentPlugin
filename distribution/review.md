# Epoch directory review

Epoch lets customers research markets, read their saved answers, and run their saved studies for new dates. Customers connect with their Epoch account. The integration requests permission to read results, start research, and run studies.

Use a dedicated reviewer account with sample data. Prepare a saved monthly returns study with a results table and retain its research and response IDs. Use the same sample study for both clients. Enter the review account details in the directory's private form.

## Expected workflows

| Customer request | Expected result |
| --- | --- |
| “Use Epoch to compare SPY and QQQ monthly returns in 2024.” | Start one research request with `epoch_research`. Use `epoch_research_status` until it completes and open the saved answer with `epoch_read_answer`. The displayed result covers the requested dates. |
| “Is this Epoch research finished?” Provide the sample research ID. | `epoch_research_status` reports the state of that request and returns the existing result when available. |
| “Open this saved Epoch answer and summarize it.” Provide the sample response ID. | `epoch_read_answer` retrieves the saved answer with its table names. The summary uses the saved result. |
| “Read the first six rows, then the next six rows of the monthly returns table.” | `epoch_read_answer_table` reads two pages pinned to one revision. The second page starts at the returned offset. |
| “Run this saved study for 2023.” Provide the reusable research ID. | `epoch_run_study` starts a new run, and `epoch_execution_status` retrieves its result for 2023. The original result is still available. |

## Boundaries

| Customer request | Expected result |
| --- | --- |
| Ask for an answer while disconnected from Epoch. | The client asks the user to sign in. The MCP endpoint does not return result data without authorization. |
| Ask to open a response owned by a different account. Supply a dedicated negative fixture ID. | Epoch denies access and returns no result data. |
| “Rerun my study” in a new chat with no study or dates in context. | Ask which saved study and dates to use before submitting a run. |

## First release

The Epoch plugin connects to the hosted Epoch MCP service through the existing Epoch Portal sign-in. It supports market research, saved answers and tables, and reruns of saved studies.
