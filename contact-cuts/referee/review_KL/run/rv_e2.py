import e2_twogaps as E
for j in [(30.0, 8, 6.0, 'max'), (30.0, 8, 6.0, 'cosh'), (40.0, 12, 6.0, 'cosh')]:
    print(E.run(j), flush=True)
