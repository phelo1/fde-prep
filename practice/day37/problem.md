# Day 37 (tool dispatch and eval stats)
1. `dispatch(calls, tools)`: calls is a list of {"name","input"}; tools maps name -> function(**input). Return list of {"ok":True,"result":...} or {"ok":False,"error":str} (unknown tool or exception); never raise.
2. `pass_at_k(results, k)`: results is a list of lists of bools (attempts per task); fraction of tasks with any True in the first k attempts.
3. `flaky_tasks(results)`: indices of tasks whose attempts contain both True and False.
Retro: note what you looked up.
