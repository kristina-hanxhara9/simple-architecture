"""Cross-cutting middleware applied to every agent invocation.

Uses the Agent Framework 1.2 ``@middleware`` decorator (introduced in 1.0,
unchanged in 1.2). The decorated function is passed to the ``Agent`` constructor
via the ``middleware=[...]`` argument.
"""

import logging

from agent_framework import middleware

logger = logging.getLogger(__name__)


@middleware
async def agent_logging_middleware(context, next_handler):
    agent_name = context.agent.name
    message_count = len(context.messages)
    logger.info(
        "[%s] Invoked with %d message(s) in context", agent_name, message_count
    )
    response = await next_handler(context)
    tool_calls = sum(1 for m in response.messages if m.role == "tool")
    logger.info(
        "[%s] Completed — %d tool call(s) made", agent_name, tool_calls
    )
    return response
