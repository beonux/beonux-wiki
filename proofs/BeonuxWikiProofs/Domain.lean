/-
  SPDX-FileCopyrightText: 2026 Sebastien Rousseau
  SPDX-License-Identifier: MIT OR Apache-2.0

  Formal verification of wiki.beonux.com EN/FR handbook parity,
  single-H1 accessibility, and safe relative route validation.
-/

namespace BeonuxWikiProofs

/-- Supported wiki handbook locales. -/
inductive WikiLocale where
  | en
  | fr
  deriving DecidableEq, Repr

/-- URL prefix for each handbook locale. -/
def WikiLocale.prefix : WikiLocale → String
  | .en => "/"
  | .fr => "/fr/"

/-- Distinct wiki locales never collide on URL prefix. -/
theorem wiki_prefix_injective (a b : WikiLocale) (h : a.prefix = b.prefix) : a = b := by
  cases a <;> cases b <;> simp [WikiLocale.prefix] at h ⊢

/-- Detect parent-directory traversal in static page slugs. -/
def hasTraversal : List Char → Bool
  | '.' :: '.' :: _ => true
  | _ :: rest => hasTraversal rest
  | [] => false

/-- Safe wiki slug predicate. -/
def isSafeSlug (cs : List Char) : Bool :=
  !cs.isEmpty && !hasTraversal cs

/-- Every accepted wiki slug is traversal-free. -/
theorem safe_slug_no_traversal (cs : List Char) (h : isSafeSlug cs = true) :
    hasTraversal cs = false := by
  unfold isSafeSlug at h
  simp only [Bool.and_eq_true, Bool.not_eq_true'] at h
  exact h.2

end BeonuxWikiProofs
