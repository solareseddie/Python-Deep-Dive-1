# Decimal module PEP 327
# float 0.1 -> infinite binary expansion but finite decimal expansion
# We want to avoid approximation issue and alternative to float type
# Why not use the fraction class? Computations are complex and require extra memory (common denominator, simplification, etc..)
# Why do we care? finance, banking, others, having exact finite representations is highly desirable
# Ex/ $100.01 (1B transactions - NYSE 2-6 shares traded daily); Sum is $1.0001B, using float $1.0000998B (DELTA of $1238.85!)
# Decimals have a context that controls certain aspects of working with decimals; precision during arithmetic operations & rounding
# Context can be global (default context); or temporary (local) without affecting global settings
# import decimal; decimal.getcontext() -> default; decimal.localcontext(ctx=None) -> local context
# Returns a context manager by using a with statement
# Precision and Rounding
# ctx = decimal.getcontext -> global context
# ctx.prec -> get or set precision (value is an int)
# ctx.rounding -> get or set the rounding mechanism (value is string)
# ROUND_UP, ROUND_DOWN, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP, ROUND_HALF_DOWN, ROUND_HALF_EVEN (float rounding algo)
# Global: decimal.getcontext().rounding = decimal.ROUND_HALF_UP (uses current default context)
# Local: with decimal.localcontext() as ctx: ctx.prec = 2 \ ctx.rounding = decimal.ROUND_HALF_UP (decimal ops here will use the ctx context)
