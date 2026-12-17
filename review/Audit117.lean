import Target117
import Erdos117Exact

/- No parameter for classification, no extra premise. -/
theorem Reader117.checked : Reader117.Claim :=
  Reader117.certify Erdos117.erdos_117.variants.profile_numeric_article

#check @Erdos117.erdos_117.variants.profile_numeric_article
#print Reader117.Claim
#print axioms Reader117.checked

open Lean in
run_cmd do
  let allowed : List Name := [`propext, `Classical.choice, `Quot.sound]
  let axioms ← Lean.collectAxioms `Reader117.checked
  for a in axioms do
    unless allowed.contains a do
      throwError "Unexpected axiom in the reader's theorem: {a}"
  logInfo "Reader117 checked the least universal bound with only the allowed axioms."
