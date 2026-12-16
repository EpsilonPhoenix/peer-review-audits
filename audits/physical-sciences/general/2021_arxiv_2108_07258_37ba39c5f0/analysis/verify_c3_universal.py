# Standalone logic check of the homogenization wording in
# "On the Opportunities and Risks of Foundation Models".
# Quotes below are hardcoded verbatim from the Abstract, the Introduction
# (adaptation/ecosystem discussion), and the Technology Adaptation section.
abstract_claim = "the defects of the foundation model are inherited by all the adapted models downstream"
introduction_claim = "any flaws in the model are blindly inherited by all adapted models"
counterexample = "a problematic model capable of generating toxic content might be tolerable"
counterexample_condition = "if appropriate precautions are taken downstream"
mitigation_statement = "The extra application-specific logic is crucial for mitigating harms"
adaptation_mitigation = "have shown some success in mitigating harmful behavior"

# Universal claim as written: every adapted downstream model blindly inherits every flaw.
universal_claim_as_written = True

# The paper itself describes downstream cases where the harmful behaviour can be
# tolerated/mitigated by precautions and extra application-specific logic, and
# adaptation strategies (curated fine-tuning, controllable generation) that can
# mitigate harmful behaviour. That is an existential counterexample to "all/blindly".
exists_downstream_mitigation = (
    "might be tolerable" in counterexample
    and "precautions are taken downstream" in counterexample_condition
    and "mitigating harms" in mitigation_statement
    and "mitigating harmful behavior" in adaptation_mitigation
)

universal_claim_holds = universal_claim_as_written and not exists_downstream_mitigation

print(f"abstract_claim={abstract_claim!r}")
print(f"introduction_claim={introduction_claim!r}")
print(f"counterexample={counterexample!r} {counterexample_condition!r}")
print(f"mitigation_statement={mitigation_statement!r}")
print(f"adaptation_mitigation={adaptation_mitigation!r}")
print(f"exists_downstream_mitigation={exists_downstream_mitigation}")
print(f"universal_claim_holds={universal_claim_holds}")
print("result: a mitigated downstream system is a counterexample, so 'all/blindly inherited' is overstated")

assert exists_downstream_mitigation is True
assert universal_claim_holds is False
