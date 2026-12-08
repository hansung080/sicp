(load "../common/testing.scm")
(load "smooth.scm")

(test "smooth"
      (lambda ()
        ;; smooth(x ↦ x + 1) = x ↦ [{(x - Δx) + 1} + (x + 1) + {(x + Δx) + 1}] / 3
        ;;                   = x ↦ x + 1
        (assert-eq ((smooth inc) 10) 11.0)
        ;; smooth(x ↦ x^2) = x ↦ {(x - Δx)^2 + x^2 + (x + Δx)^2} / 3
        ;;                 = x ↦ x^2 + (2/3)(Δx)^2
        (assert-eq ((smooth square) 10) 100.00000000006666)
        (assert-eq ((smooth square) 5) 25.000000000066663)))

(test "smooth-nth"
      (lambda ()
        ;; smooth-nth(x ↦ x + 1, n) = x ↦ smooth^n(x ↦ x + 1)(x)
        (assert-eq ((smooth-nth inc 0) 10) 11)
        (assert-eq ((smooth-nth inc 1) 10) 11.0)
        (assert-eq ((smooth-nth inc 2) 10) 11.0)
        (assert-eq ((smooth-nth inc 3) 10) 11.0)
        ;; smooth-nth(x ↦ x^2, n) = x ↦ smooth^n(x ↦ x^2)(x)
        (assert-eq ((smooth-nth square 0) 10) 100)
        (assert-eq ((smooth-nth square 1) 10) 100.00000000006666)
        (assert-eq ((smooth-nth square 2) 10) 100.00000000013334)
        (assert-eq ((smooth-nth square 3) 10) 100.00000000020002)
        (assert-eq ((smooth-nth square 2) 5) 25.000000000133337)))
