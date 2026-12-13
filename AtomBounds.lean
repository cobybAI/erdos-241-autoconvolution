import Mathlib

/-!
Five supporting algebraic theorems checked in the Lean web editor.
The algebraic consequences below take the analytic
inequalities as hypotheses. No formalization of the stationary process or of
the integer-to-limit passage is intended here.
-/

namespace Erdos241Edge

noncomputable def majorant (b x : ℝ) : ℝ :=
  x * (1 - b * (2 - x)) ^ 2 / 2

theorem majorant_nonneg (b x : ℝ) (hx : 0 ≤ x) :
    0 ≤ majorant b x := by
  unfold majorant
  positivity

theorem majorant_at_two (b : ℝ) : majorant b 2 = 1 := by
  unfold majorant
  ring

theorem atom_upper (p D a : ℝ) (ha : 0 < a)
    (hm : ∀ b : ℝ, 2*p ≤ 1 - 2*b*D + b^2*a) :
    p ≤ (1 - D^2/a)/2 := by
  have h := hm (D/a)
  have he : 1 - 2*(D/a)*D + (D/a)^2*a = 1 - D^2/a := by
    field_simp [ha.ne'] <;> ring
  rw [he] at h
  linarith

theorem atom_lower (p D β : ℝ) (hp : D ≤ 4*p)
    (hb : 0 < β) (hc : β ≤ 23/40) (hd : 2/(9*β) ≤ D) :
    483/5000 < p := by
  have h : (80:ℝ)/207 ≤ 2/(9*β) := by
    apply (le_div_iff₀ (by positivity : 0 < 9*β)).2
    linarith
  linarith

-- The two one-site squared-radius distributions used for separation.
theorem shell_moments :
    ((9:ℝ)/10*(2/3) + (1:ℝ)/10*4 = 1) ∧
    ((9:ℝ)/10*(2/3)^2 + (1:ℝ)/10*4^2 = 2) ∧
    ((9:ℝ)/10*(2/3)^3 + (1:ℝ)/10*4^3 = 20/3) := by
  norm_num

end Erdos241Edge
#print axioms Erdos241Edge.majorant_nonneg
#print axioms Erdos241Edge.majorant_at_two
#print axioms Erdos241Edge.atom_upper
#print axioms Erdos241Edge.atom_lower
#print axioms Erdos241Edge.shell_moments
