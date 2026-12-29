import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-12/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/agentic-frameworks-protocols-deep-dive/'


def intro(ch, slug, title, does, minutes, real):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 12 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. {real} Versions reflect December 2026; these libraries change quickly, so if an API has moved, check the library's migration guide.""")


md = lambda t: ('md', t)
which = sys.argv[1:] or [f'12.{i}' for i in range(2, 10)]
QUIET = "import os, warnings, logging\nos.environ.update(CREWAI_DISABLE_TELEMETRY='true', OTEL_SDK_DISABLED='true', CREWAI_TRACING_ENABLED='false')\nwarnings.filterwarnings('ignore'); logging.disable(logging.WARNING)"

if '12.2' in which:
    build(OUT + '12-2-langgraph-durable-approval.ipynb', [
        intro('12.2', '12-2-langchain-and-langgraph-deep-dive', 'LangGraph: state, branches, checkpoints and a human approval',
              ['Build a claims graph with typed state and a reducer', 'Branch with a conditional edge', 'Pause for a person with `interrupt`, then resume the same thread with `Command`', 'Inspect checkpoint history'], 15,
              'This uses the real **LangGraph** library with plain Python nodes, so no API key is needed.'),
        ('code', "%pip install -q \"langgraph>=1.0\""),
        md("## 1. State, nodes and a reducer\n`log` uses `operator.add` as its **reducer**: each node's update is appended instead of overwriting (Chapter 11.6)."),
        ('code', """import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

class Claim(TypedDict):
    claim_id: str
    amount: float
    decision: str
    log: Annotated[list[str], operator.add]

def assess(s: Claim):
    return {'log': [f"assessed {s['amount']:,.0f}"]}

def approval(s: Claim):
    answer = interrupt({'question': f"Approve payout of {s['amount']:,.0f} for {s['claim_id']}?"})   # pauses the run here
    return {'decision': answer, 'log': [f'approver said {answer}']}

def pay(s: Claim):
    return {'log': ['paid'] if s.get('decision', 'yes') == 'yes' else ['not paid: declined']}"""),
        md("## 2. Edges, including a conditional one, and a checkpointer"),
        ('code', """g = StateGraph(Claim)
g.add_node('assess', assess); g.add_node('approval', approval); g.add_node('pay', pay)
g.add_edge(START, 'assess')
g.add_conditional_edges('assess', lambda s: 'approval' if s['amount'] > 5_000 else 'pay', ['approval', 'pay'])
g.add_edge('approval', 'pay'); g.add_edge('pay', END)
app = g.compile(checkpointer=InMemorySaver())     # use a database-backed saver in production
for e in app.get_graph().edges: print(f"{e.source:10s} -> {e.target:10s} {'(conditional)' if e.conditional else ''}")"""),
        md("## 3. A small claim runs straight through"),
        ('code', """r = app.invoke({'claim_id': 'C-11', 'amount': 800, 'log': []}, {'configurable': {'thread_id': 'C-11'}})
print(r['log'])"""),
        md("## 4. A large claim pauses for approval\nThe run stops at `interrupt`. State is saved under the thread ID, so a different process could resume it later."),
        ('code', """cfg = {'configurable': {'thread_id': 'C-88'}}
r = app.invoke({'claim_id': 'C-88', 'amount': 7_500, 'log': []}, cfg)
print('waiting for:', r['__interrupt__'][0].value)
print('next node:', app.get_state(cfg).next)"""),
        md("## 5. Resume with the person's answer"),
        ('code', """r = app.invoke(Command(resume='yes'), cfg)
print(r['log'])
print('checkpoints for this thread:', len(list(app.get_state_history(cfg))))"""),
        md("## Try it\n1. Resume a new large claim with `'no'`. What does the log say?\n2. Add a `fraud_check` node between `assess` and the branch.\n3. Why does a production system need a database-backed checkpointer, not `InMemorySaver`?"),
    ], kernel='fw')

if '12.3' in which:
    build(OUT + '12-3-crewai-crews-and-flows.ipynb', [
        intro('12.3', '12-3-crewai-deep-dive', 'CrewAI: a crew of roles and a flow that routes',
              ['Run a three-role onboarding crew with tasks that share context', 'Build a Flow with `@start`, `@router` and `@listen` that routes disputes deterministically', 'See when to use a Crew and when to use a Flow'], 15,
              'This uses the real **CrewAI** library. A small scripted stand-in replaces the LLM so it runs without a key; set a real `llm=` to use a model.'),
        ('code', "%pip install -q crewai"),
        ('code', QUIET),
        md("## 1. A crew: roles, goals, tasks and shared context"),
        ('code', """from crewai import Agent, Task, Crew, Process, BaseLLM

class ScriptedLLM(BaseLLM):
    \"\"\"Stands in for an LLM: answers by role so the crew runs without a key.\"\"\"
    def call(self, messages, tools=None, callbacks=None, available_functions=None, from_task=None, from_agent=None, response_model=None):
        role = from_agent.role if from_agent else ''
        if 'Screener' in role: ans = 'No sanctions match for Acme Ltd (EU, UN and OFAC lists).'
        elif 'Analyst' in role: ans = 'Revenue 12.4m, leverage 2.1x: within risk appetite.'
        else: ans = 'Recommend approval: sanctions clear and financials within appetite. Analyst to sign off.'
        return 'Thought: I now know the final answer\\nFinal Answer: ' + ans
    def supports_function_calling(self): return False

llm = ScriptedLLM(model='scripted')
screener = Agent(role='Sanctions Screener', goal='Screen the client against sanctions lists', backstory='Compliance specialist', llm=llm)
analyst  = Agent(role='Credit Analyst', goal='Assess the client financials', backstory='Corporate credit analyst', llm=llm)
lead     = Agent(role='Onboarding Lead', goal='Recommend an onboarding decision', backstory='Relationship manager', llm=llm)
t1 = Task(description='Screen {client}.', expected_output='Sanctions result', agent=screener)
t2 = Task(description='Assess {client} financials.', expected_output='Credit view', agent=analyst)
t3 = Task(description='Recommend a decision for {client}.', expected_output='One-line recommendation', agent=lead, context=[t1, t2])
crew = Crew(agents=[screener, analyst, lead], tasks=[t1, t2, t3], process=Process.sequential)
out = await crew.kickoff_async(inputs={'client': 'Acme Ltd'})   # in a plain script: crew.kickoff(...)
for t in out.tasks_output: print(f'{t.agent:20s} -> {t.raw}')"""),
        md("## 2. A flow: deterministic routing around agents\nFlows give you explicit, testable control: `@start` begins, `@router` returns a label, `@listen(label)` runs on that label. A crew can be one step inside a flow."),
        ('code', """from crewai.flow.flow import Flow, start, listen, router
from pydantic import BaseModel

class Dispute(BaseModel):
    text: str = ''
    amount: float = 0
    kind: str = ''
    log: list[str] = []

class DisputeFlow(Flow[Dispute]):
    @start()
    def classify(self):
        self.state.kind = 'fraud' if 'did not make' in self.state.text else 'billing'
        self.state.log.append(f'classified: {self.state.kind}')
    @router(classify)
    def route(self):
        if self.state.kind == 'fraud': return 'fraud'
        return 'small' if self.state.amount <= 500 else 'review'
    @listen('fraud')
    def block(self): self.state.log.append('card blocked; fraud team notified'); return 'fraud path'
    @listen('small')
    def refund(self): self.state.log.append('automatic refund'); return 'refunded'
    @listen('review')
    def analyst(self): self.state.log.append('sent to an analyst'); return 'queued'

for text, amount in [('charged twice for a hotel', 120), ('I did not make this purchase', 900), ('wrong amount on invoice', 2_400)]:
    f = DisputeFlow(suppress_flow_events=True); result = await f.kickoff_async(inputs={'text': text, 'amount': amount})
    print(f'{text:30s} {amount:>6,} -> {result:10s} {f.state.log}')"""),
        md("## Try it\n1. Add a fourth task to the crew that depends only on the analyst.\n2. Put the crew inside the flow's `review` branch.\n3. Which parts of your process need a Flow's determinism, and which a Crew's autonomy?"),
    ], kernel='fwc')

if '12.4' in which:
    build(OUT + '12-4-agent-framework-workflow.ipynb', [
        intro('12.4', '12-4-microsoft-agent-framework-autogen-semantic-kernel-deep-dive', 'Microsoft Agent Framework: a checkpointed workflow',
              ['Build a claims workflow from executors and conditional edges', 'Run three claims down three different paths', 'Count the checkpoints the workflow saved'], 15,
              'This uses the real **Microsoft Agent Framework** (Python) workflow engine with plain function executors, so no key is needed. Agents plug into the same graph as executors.'),
        ('code', "%pip install -q agent-framework-core"),
        ('code', QUIET),
        md("## 1. Executors are steps; edges carry messages"),
        ('code', """from agent_framework import WorkflowBuilder, WorkflowContext, executor, InMemoryCheckpointStorage

@executor(id='intake')
async def intake(claim: dict, ctx: WorkflowContext[dict]) -> None:
    await ctx.send_message({**claim, 'docs_ok': set(claim['required']) <= set(claim['docs'])})

@executor(id='assess')
async def assess(claim: dict, ctx: WorkflowContext[dict]) -> None:
    await ctx.send_message({**claim, 'payout': min(claim['claimed'], 10_000)})

@executor(id='request_docs')
async def request_docs(claim: dict, ctx: WorkflowContext[str, str]) -> None:
    await ctx.yield_output(f"{claim['id']}: request {sorted(set(claim['required']) - set(claim['docs']))}")

@executor(id='approval')
async def approval(claim: dict, ctx: WorkflowContext[str, str]) -> None:
    await ctx.yield_output(f"{claim['id']}: needs approval for {claim['payout']:,}")

@executor(id='pay')
async def pay(claim: dict, ctx: WorkflowContext[str, str]) -> None:
    await ctx.yield_output(f"{claim['id']}: pay {claim['payout']:,}")"""),
        md("## 2. Build the graph with conditional edges and checkpoint storage"),
        ('code', """store = InMemoryCheckpointStorage()
wf = (WorkflowBuilder(start_executor=intake, checkpoint_storage=store, name='claims')
      .add_edge(intake, assess, condition=lambda c: c['docs_ok'])
      .add_edge(intake, request_docs, condition=lambda c: not c['docs_ok'])
      .add_edge(assess, approval, condition=lambda c: c['payout'] > 5_000)
      .add_edge(assess, pay, condition=lambda c: c['payout'] <= 5_000)
      .build())
claims = [dict(id='C-1', claimed=800, required=['form'], docs=['form']),
          dict(id='C-2', claimed=7_500, required=['form', 'invoice'], docs=['form', 'invoice']),
          dict(id='C-3', claimed=300, required=['form', 'photo'], docs=['form'])]
for c in claims:
    result = await wf.run(c); print(result.get_outputs())
print('checkpoints saved:', len(await store.list_checkpoints(workflow_name='claims')))"""),
        md("In production, swap `InMemoryCheckpointStorage` for durable storage, add **middleware** (content safety, logging, policy) around agents, and use the human-in-the-loop request/response pattern at the approval step."),
        md("## Try it\n1. Add a `fraud_check` executor between `intake` and `assess`.\n2. Use `add_fan_out_edges` to run two checks in parallel.\n3. Which steps would you replace with an `Agent`?"),
    ], kernel='fwc')

if '12.5' in which:
    build(OUT + '12-5-openai-agents-sdk.ipynb', [
        intro('12.5', '12-5-openai-agents-sdk-and-responses-api-deep-dive', 'OpenAI Agents SDK: tools, handoffs, guardrails and sessions',
              ['Give an agent a function tool and run it', 'Hand off from a front-desk agent to a refunds agent', 'Block an input with a guardrail', 'Keep conversation history in a session'], 15,
              'This uses the real **OpenAI Agents SDK**. A small scripted model stands in for the LLM so it runs without a key; remove `model=` and set `OPENAI_API_KEY` to use a real model.'),
        ('code', "%pip install -q openai-agents"),
        md("## 1. A scripted model (only so this runs without a key)"),
        ('code', """import json, re, uuid
from agents import (Agent, Runner, function_tool, ModelResponse, Usage, set_tracing_disabled, input_guardrail,
                    GuardrailFunctionOutput, InputGuardrailTripwireTriggered, SQLiteSession)
from agents.models.interface import Model
from openai.types.responses import ResponseOutputMessage, ResponseOutputText, ResponseFunctionToolCall
set_tracing_disabled(True)   # tracing normally goes to the OpenAI dashboard

def say(text):
    return ResponseOutputMessage(id='m_' + uuid.uuid4().hex[:8], type='message', role='assistant', status='completed',
                                 content=[ResponseOutputText(type='output_text', text=text, annotations=[])])
def call(name, args):
    return ResponseFunctionToolCall(id='fc_' + uuid.uuid4().hex[:8], call_id='c_' + uuid.uuid4().hex[:8], type='function_call', name=name, arguments=json.dumps(args))

class ScriptedModel(Model):
    async def get_response(self, system_instructions, input, model_settings, tools, output_schema, handoffs, tracing, *,
                           previous_response_id=None, conversation_id=None, prompt=None):
        items = input if isinstance(input, list) else [{'role': 'user', 'content': input}]
        last = items[-1]
        if isinstance(last, dict) and last.get('type') == 'function_call_output':
            out = say('Refunds team here: which payment should we refund?') if 'assistant' in str(last['output']) else say(f"Payment status: {last['output']}")
        else:
            text = str(next((i.get('content') for i in reversed(items) if isinstance(i, dict) and i.get('role') == 'user'), ''))
            if 'refund' in text.lower() and handoffs: out = call(handoffs[0].tool_name, {})
            elif m := re.search(r'P-\\d{4}', text): out = call('get_payment', {'payment_id': m.group(0)})
            else: out = say('How can I help with your payment?')
        return ModelResponse(output=[out], usage=Usage(requests=1, input_tokens=50, output_tokens=12, total_tokens=62), response_id=None)
    def stream_response(self, *a, **k): raise NotImplementedError
model = ScriptedModel()"""),
        md("## 2. Tools, a handoff and a guardrail"),
        ('code', """@function_tool
def get_payment(payment_id: str) -> str:
    \"\"\"Look up a payment's status by ID, e.g. P-1001.\"\"\"
    return {'P-1001': 'settled, 120.00'}.get(payment_id, 'not found')

@input_guardrail
async def no_card_numbers(ctx, agent, user_input):
    hit = bool(re.search(r'\\b\\d{16}\\b', str(user_input)))
    return GuardrailFunctionOutput(output_info={'card_number_found': hit}, tripwire_triggered=hit)

refunds = Agent(name='Refunds', instructions='Handle refund requests.', model=model, tools=[get_payment])
front = Agent(name='Front desk', instructions='Answer payment questions; hand refunds to the Refunds agent.',
              model=model, tools=[get_payment], handoffs=[refunds], input_guardrails=[no_card_numbers])"""),
        md("## 3. Run it"),
        ('code', """r = await Runner.run(front, 'What is the status of P-1001?'); print(f'{r.last_agent.name:10s} | {r.final_output}')
r = await Runner.run(front, 'I want a refund');              print(f'{r.last_agent.name:10s} | {r.final_output}')
print('items:', [type(i).__name__ for i in r.new_items])
try:
    await Runner.run(front, 'My card number is 4111111111111111')
except InputGuardrailTripwireTriggered:
    print('Front desk | blocked by the input guardrail before the model ran')"""),
        md("## 4. Sessions keep history between runs"),
        ('code', """session = SQLiteSession('client-42')          # in memory by default; pass a file path to persist
await Runner.run(front, 'Status of P-1001?', session=session)
await Runner.run(front, 'Thanks', session=session)
print('items stored for client-42:', len(await session.get_items()))"""),
        md("## Try it\n1. Add an output guardrail that blocks any answer containing an account number.\n2. Turn the Refunds agent into a tool of the front desk (`refunds.as_tool(...)`) instead of a handoff. What changes?\n3. With a real key, remove `model=` and run the same code."),
    ], kernel='fw')

if '12.6' in which:
    build(OUT + '12-6-mcp-server-and-client.ipynb', [
        intro('12.6', '12-6-model-context-protocol-mcp-deep-dive-and-architecture', 'MCP: build a server and call it',
              ['Expose a tool, a resource and a prompt from an MCP server', 'Connect a client, list and call them', 'Return a tool error the model can act on'], 15,
              'This uses the official **MCP Python SDK** (v2, speaking the 2026-07-28 protocol) with the client and server in the same process, so nothing needs to be deployed.'),
        ('code', "%pip install -q \"mcp>=2\""),
        ('code', "import logging; logging.getLogger('mcp').setLevel(logging.CRITICAL)"),
        md("## 1. A server with the three primitives"),
        ('code', """from mcp import Client
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

server = MCPServer('fx-desk')
RATES = {'EURUSD': 1.09, 'GBPUSD': 1.27}

@server.tool()
def get_fx_rate(pair: str) -> float:
    \"\"\"Latest FX rate for a currency pair such as EURUSD.\"\"\"
    if pair not in RATES:
        raise ToolError(f'unknown pair {pair}; use one of {sorted(RATES)}')   # returned to the model, not a crash
    return RATES[pair]

@server.resource('policy://fx-limits')
def fx_limits() -> str:
    \"\"\"The desk's FX limits.\"\"\"
    return 'Max 1,000,000 USD equivalent per trade; above that needs a dealer.'

@server.prompt()
def explain_rate(pair: str) -> str:
    return f\"Explain today's {pair} rate to a retail client in two plain sentences.\""""),
        md("## 2. A client discovers and calls them"),
        ('code', """async with Client(server) as client:            # in tests you can pass the server object; in production, a URL
    print('protocol version:', client.protocol_version)
    tools = await client.list_tools()
    for t in tools.tools: print('tool:', t.name, '|', t.description, '|', t.input_schema)
    r = await client.call_tool('get_fx_rate', {'pair': 'EURUSD'})
    print('call:', r.content[0].text, '| structured:', r.structured_content)
    r = await client.call_tool('get_fx_rate', {'pair': 'XXXYYY'})
    print('error result:', r.is_error, '|', r.content[0].text)
    res = await client.list_resources(); print('resources:', [str(x.uri) for x in res.resources])
    print('read:', (await client.read_resource('policy://fx-limits')).contents[0].text)
    p = await client.get_prompt('explain_rate', {'pair': 'EURUSD'}); print('prompt:', p.messages[0].content.text)"""),
        md("Since the 2026-07-28 revision, MCP is **stateless**: each request carries its protocol version and client capabilities, so servers can sit behind an ordinary load balancer. In production, serve over Streamable HTTP with OAuth, and allow-list which servers your agents may use."),
        md("## Try it\n1. Add a `convert(amount, pair)` tool and call it.\n2. Raise a `ToolError` when the amount exceeds the limit in the resource.\n3. Which internal systems would you expose as MCP servers first?"),
    ], kernel='fw')

if '12.7' in which:
    build(OUT + '12-7-a2a-task-lifecycle.ipynb', [
        intro('12.7', '12-7-agent-to-agent-a2a-protocols-and-interoperability-standards', 'A2A: discovery, a task lifecycle and a signed card',
              ['Publish and verify an agent card', 'Run tasks through submitted, working, input-required and completed', 'Stream status updates and resume a task that needed input'], 15,
              'Plain Python that follows the shapes of the A2A v1.0 specification (agent card, tasks, states, artifacts), so you can see the protocol without running servers. An HMAC stands in for the card signature.'),
        md("## 1. The agent card, published at `/.well-known/agent-card.json`"),
        ('code', """import json, hmac, hashlib, uuid
CARD = {'name': 'KYC Check Agent', 'description': 'Screens a customer against sanctions and PEP lists.',
        'url': 'https://kyc.example.com/a2a', 'version': '1.0.0',
        'capabilities': {'streaming': True, 'pushNotifications': True},
        'skills': [{'id': 'screen_customer', 'name': 'Screen customer', 'description': 'Screen a named person; needs date of birth.'}],
        'securitySchemes': {'oauth': {'type': 'oauth2'}}}
KEY = b'issuer-signing-key'      # stands in for the issuer's private key
def sign(card): return hmac.new(KEY, json.dumps(card, sort_keys=True).encode(), hashlib.sha256).hexdigest()
signature = sign(CARD)
def verify(card, sig): return hmac.compare_digest(sign(card), sig)
print('card verified:', verify(CARD, signature))
tampered = {**CARD, 'url': 'https://evil.example.com/a2a'}
print('tampered card verified:', verify(tampered, signature))"""),
        md("## 2. A remote agent with a task lifecycle\nStates: `submitted → working → (input-required) → completed | failed | canceled | rejected`."),
        ('code', """class KycAgent:
    def __init__(self): self.tasks = {}
    def send_message(self, text, task_id=None):
        t = self.tasks.get(task_id) or {'id': task_id or 't-' + uuid.uuid4().hex[:6], 'history': [], 'artifacts': []}
        t['history'].append(text); self.tasks[t['id']] = t
        updates = [('submitted' if len(t['history']) == 1 else 'working'), 'working']
        name = t['history'][0]; dob = next((h for h in t['history'][1:] if h.startswith('dob:')), None)
        if not dob:
            t['state'] = 'input-required'; updates.append('input-required: date of birth needed')
        else:
            hit = name.lower() == 'ivan petrov' and dob == 'dob:1971-03-02'
            t['artifacts'] = [{'name': 'screening', 'parts': [{'text': f"{name}: {'POSSIBLE MATCH, analyst review' if hit else 'clear'}"}]}]
            t['state'] = 'completed'; updates.append('completed')
        return t, updates
agent = KycAgent()"""),
        md("## 3. Stream updates; supply missing input; finish"),
        ('code', """t, ups = agent.send_message('Ana Silva');                     print(t['id'], ups)
t, ups = agent.send_message('dob:1988-06-14', task_id=t['id']);   print(t['id'], ups, '->', t['artifacts'][0]['parts'][0]['text'])
t, ups = agent.send_message('Ivan Petrov');                   print(t['id'], ups)
t, ups = agent.send_message('dob:1971-03-02', task_id=t['id']);   print(t['id'], ups, '->', t['artifacts'][0]['parts'][0]['text'])"""),
        md("The client never saw the KYC agent's lists or tools: A2A keeps the remote agent **opaque**. Results can arrive by polling, streaming (SSE) or push notifications to a webhook."),
        md("## Try it\n1. Add a `rejected` state for requests outside the agent's skills.\n2. What should the client do if a task stays `working` past its deadline?"),
    ])

if '12.8' in which:
    build(OUT + '12-8-otel-genai-traces.ipynb', [
        intro('12.8', '12-8-the-wider-tool-ecosystem-vector-stores-orchestration-observability', 'Trace an agent run with OpenTelemetry',
              ['Emit spans for an agent run, its model calls and its tool calls', 'Use GenAI attribute names (gen_ai.*)', 'Find the slowest step and the token cost from the spans'], 12,
              'This uses the real **OpenTelemetry SDK** with an in-memory exporter, so no backend is needed. In production you would export over OTLP to Langfuse, Phoenix, Datadog or similar.'),
        ('code', "%pip install -q opentelemetry-sdk"),
        md("## 1. A tracer that keeps spans in memory"),
        ('code', """import time, random
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
exporter = InMemorySpanExporter()
provider = TracerProvider(); provider.add_span_processor(SimpleSpanProcessor(exporter))
tracer = provider.get_tracer('claims-agent')"""),
        md("## 2. An agent run with nested model and tool spans\nAttribute names follow the OpenTelemetry GenAI semantic conventions (still in *development* status, so check the current names)."),
        ('code', """r = random.Random(3)
def model_call(step, tin, tout, secs):
    with tracer.start_as_current_span(f'chat {step}') as s:
        s.set_attribute('gen_ai.operation.name', 'chat'); s.set_attribute('gen_ai.request.model', 'example-model')
        s.set_attribute('gen_ai.usage.input_tokens', tin); s.set_attribute('gen_ai.usage.output_tokens', tout); time.sleep(secs)
def tool_call(name, secs, ok=True):
    with tracer.start_as_current_span(f'execute_tool {name}') as s:
        s.set_attribute('gen_ai.operation.name', 'execute_tool'); s.set_attribute('gen_ai.tool.name', name); time.sleep(secs)
        if not ok: s.set_status(trace.Status(trace.StatusCode.ERROR, 'timeout'))
with tracer.start_as_current_span('invoke_agent claims-agent') as root:
    root.set_attribute('gen_ai.operation.name', 'invoke_agent'); root.set_attribute('gen_ai.agent.name', 'claims-agent')
    model_call('plan', 2_400, 180, 0.12)
    tool_call('get_policy', 0.05)
    tool_call('get_claim_history', 0.40, ok=False)       # a slow, failed call
    tool_call('get_claim_history', 0.08)                 # the retry
    model_call('answer', 3_100, 260, 0.15)"""),
        md("## 3. Read the trace"),
        ('code', """spans = exporter.get_finished_spans()
for s in sorted(spans, key=lambda s: s.start_time):
    ms = (s.end_time - s.start_time) / 1e6
    print(f'{s.name:32s} {ms:7.0f} ms  {s.status.status_code.name:5s} {dict((k, v) for k, v in s.attributes.items() if "tokens" in k)}')
slow = max((s for s in spans if s.attributes.get('gen_ai.operation.name') != 'invoke_agent'), key=lambda s: s.end_time - s.start_time)
tin = sum(s.attributes.get('gen_ai.usage.input_tokens', 0) for s in spans); tout = sum(s.attributes.get('gen_ai.usage.output_tokens', 0) for s in spans)
print(f'\\nslowest step: {slow.name}; tokens in {tin:,}, out {tout:,}; cost at 3/15 per million: {tin * 3e-6 + tout * 15e-6:.4f}')"""),
        md("## Try it\n1. Add a `retrieval` span for a vector search with the number of chunks returned.\n2. Which attributes would you **not** record (prompts with personal data)?"),
    ], kernel='fw')

if '12.9' in which:
    build(OUT + '12-9-framework-comparison-matrix.ipynb', [
        intro('12.9', '12-9-framework-comparison-matrix', 'The Phase 12 comparison matrix',
              ['Load one matrix covering four frameworks on the dimensions this phase measured', 'Filter by your hard requirements', 'Save a dated copy for your decision record'], 10,
              'Plain Python and pandas. Every cell reflects the Phase 12 chapters as of December 2026.'),
        ('code', """import pandas as pd
cols = ['control flow', 'durable state / resume', 'human approval', 'MCP', 'A2A', 'tracing', 'license', 'managed option']
M = pd.DataFrame({
 'LangGraph 1.x':                 ['explicit graph', 'checkpointers; durable execution', 'interrupt + Command', 'via adapters', 'via integrations', 'LangSmith; OTel', 'MIT', 'LangSmith Deployment'],
 'CrewAI 1.x':                    ['crews (roles) + flows (events)', 'flow state persistence', 'HITL in flows', 'yes', 'yes (optional extra)', 'built-in; OTel', 'MIT', 'CrewAI enterprise platform'],
 'Microsoft Agent Framework 1.x': ['workflows (graph) + agents', 'checkpointing and hydration', 'request/response, approvals', 'yes', 'yes', 'OpenTelemetry', 'MIT', 'Foundry Agent Service'],
 'OpenAI Agents SDK':             ['agent loop, handoffs, agents-as-tools', 'sessions; resumable runs', 'tool approvals', 'yes', 'not built in', 'built-in tracing', 'MIT', 'OpenAI API hosted tools'],
}, index=cols).T
M"""),
        ('code', "M[M['control flow'].str.contains('graph')][['control flow', 'durable state / resume']]"),
        ('code', """need = {'MCP': 'yes', 'human approval': ''}
ok = M[(M['MCP'].str.startswith('yes'))]
print('Frameworks with native MCP support:', list(ok.index))"""),
        ('code', "import datetime; M.assign(checked_on=str(datetime.date.today())).to_csv('phase12_matrix.csv'); print('saved phase12_matrix.csv')"),
        md("## Try it\nAdd a row for a framework your organization already uses, and a column for your top requirement. Re-check every cell before deciding."),
    ])
