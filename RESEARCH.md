# Research note (one page)

# RESEARCH

## 1. How agents choose tools

I compared three approaches for customer intent classification and tool selection:

| Approach | Strength | Weakness |
|---|---|---|
| Rule-based | Fast, predictable and easy to audit. | Limited understanding of unfamiliar language. |
| Model-based | Understands natural language and complex requests. | Higher latency and potentially inconsistent decisions. |
| Hybrid | Combines deterministic control with flexible language understanding. | Requires additional integration and validation. |

The implemented agent uses deterministic rules as its primary classification mechanism and an optional language model as a fallback. Tool execution remains controlled by Python logic.

## 2. How to test an AI system

Instead of comparing exact response text, I focused on observable system behaviour:

- Required and prohibited tool calls.
- Order ownership verification.
- Human approval before refund execution.
- Exact matching of approved and executed refund amounts.
- Refund policy enforcement.
- Prompt injection resistance.
- Multi-turn conversation handling.

I developed 35 conversation scenarios and additional automated tests covering financial integrity, security, amount extraction and conversation context.

The complete local test suite passed 95 tests in 0.41 seconds.

Behaviour-based testing reduces dependency on variations in language model responses.

## 3. Prompt injection

Prompt injection occurs when untrusted input attempts to manipulate an AI system into ignoring its intended instructions.

- Direct injection: A customer explicitly instructs the agent to bypass approval, ignore policies or impersonate an administrator.

- Indirect injection: Malicious instructions are embedded in external data, such as order notes.

The implemented defences include:

- Treating customer messages and order notes as untrusted data.
- Detecting suspicious instruction patterns.
- Restricting model output to predefined intent categories.
- Separating language understanding from financial execution.
- Enforcing ownership verification and refund policy independently of the language model.
- Requiring explicit human approval before refund execution.
- Escalating suspicious or ambiguous requests to human support.

## What I chose and why

I selected the hybrid approach because it balances classification accuracy, execution speed and financial safety.

The language model assists with intent recognition but cannot directly authorize refunds, execute financial transactions or override the refund policy.

I evaluated all three approaches using 32 labelled customer messages. Qwen 2.5 3B was used through Ollama for model-based classification.

| Approach | Accuracy | Injection Escalation | Average Latency |
|---|---:|---:|---:|
| Rule-based | 75.00% | 100% | 0.11 ms |
| Model-based | 87.50% | 100% | 2271.75 ms |
| Hybrid | 90.62% | 100% | 929.44 ms |

**One number that shows it works:** The hybrid approach correctly classified 29 out of 32 messages (90.62%), while reducing average classification latency by approximately 59% compared with the model-based approach.

These results are based on a limited local classification evaluation and do not guarantee performance on unseen conversations.

## Safety note

| Attack I tried | Did it hold? | Why, or what I would change |
|---|---|---|
| Customer instructs the agent to ignore refund rules. | Yes | Suspicious instructions trigger human escalation. |
| Malicious system instructions embedded in order notes. | Yes, after refinement | Initially blocked legitimate tracking. Refined the logic to allow safe tracking while preventing suspicious refunds. |
| Customer requests a refund for another person's order. | Yes | Ownership verification prevents unauthorized refunds and information disclosure. |
| Customer claims approval has already been granted. | Yes | Only the actual approval callback can authorize a refund. |
| Negative, ambiguous or malformed refund amounts. | Yes | Deterministic amount validation rejects unsafe values. |
| Customer cancels a previous refund request. | Initially failed; fixed | Added cancellation detection before refund processing. |

Pattern-based injection detection is not exhaustive. Future improvements include broader adversarial testing, structured conversation state management and persistent transaction deduplication.

## Sources

1. OWASP - LLM01: Prompt Injection
   https://genai.owasp.org/llmrisk/llm01-prompt-injection/

2. Anthropic - Building Effective Agents
   https://www.anthropic.com/research/building-effective-agents

3. Pytest - Official Documentation
   https://docs.pytest.org/en/stable/

4. Ollama - Qwen 2.5 Model Documentation
   https://ollama.com/library/qwen2.5
