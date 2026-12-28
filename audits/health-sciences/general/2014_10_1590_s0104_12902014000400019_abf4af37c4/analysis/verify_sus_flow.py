# Standalone arithmetic check for Coriolano-Marinus et al. (2014), Saude Soc. 23(4):1356-1369
# Numbers embedded verbatim from Metodos (sec:m_todo) and Quadro 1
search1_included = 13
lilacs2_total = 92
lilacs2_exclusions = [63, 10, 2, 1, 2]
lilacs2_after_excl = lilacs2_total - sum(lilacs2_exclusions)
lilacs2_final = 9
print(f"Search 2 after exclusions: {lilacs2_total} - {sum(lilacs2_exclusions)} = {lilacs2_after_excl} (reported: 14)")
print(f"Search 1 + Search 2 final: {search1_included} + {lilacs2_final} = {search1_included + lilacs2_final} (reported total: 29, gap={29 - (search1_included + lilacs2_final)})")
print(f"Search 1 + Search 2 pre-reading: {search1_included} + {lilacs2_after_excl} = {search1_included + lilacs2_after_excl} (still != 29, gap={29 - (search1_included + lilacs2_after_excl)})")
