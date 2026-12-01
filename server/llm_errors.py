# server/llm_errors.py (Task 3 creates it with just this; Task 5 adds the timeout and status helpers)
class MalformedReplyError(Exception):
    """The model answered, but not with anything we can use."""