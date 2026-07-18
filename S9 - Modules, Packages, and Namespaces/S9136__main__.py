import S9136_timing

code = '[x**3 for x in range(1_000)]'

print(code)
result = S9136_timing.timeit(code, 10)
print(result)