(load "../common/testing.scm")
(load "repeated.scm")

(test "repeated1"
      (lambda ()
        ;; repeated(x ↦ x + 1, n) = x ↦ x + n
        (assert-eq ((repeated1 inc 0) 10) 10)
        (assert-eq ((repeated1 inc 1) 10) 11)
        (assert-eq ((repeated1 inc 2) 10) 12)
        (assert-eq ((repeated1 inc 3) 10) 13)
        ;; repeated(x ↦ x^2, n) = x ↦ x^(2^n)
        (assert-eq ((repeated1 square 0) 10) 10)
        (assert-eq ((repeated1 square 1) 10) 100)
        (assert-eq ((repeated1 square 2) 10) 10000)
        (assert-eq ((repeated1 square 3) 10) 100000000)
        (assert-eq ((repeated1 square 2) 5) 625)))

(test "repeated2"
      (lambda ()
        ;; repeated(x ↦ x + 1, n) = x ↦ x + n
        (assert-eq ((repeated2 inc 0) 10) 10)
        (assert-eq ((repeated2 inc 1) 10) 11)
        (assert-eq ((repeated2 inc 2) 10) 12)
        (assert-eq ((repeated2 inc 3) 10) 13)
        ;; repeated(x ↦ x^2, n) = x ↦ x^(2^n)
        (assert-eq ((repeated2 square 0) 10) 10)
        (assert-eq ((repeated2 square 1) 10) 100)
        (assert-eq ((repeated2 square 2) 10) 10000)
        (assert-eq ((repeated2 square 3) 10) 100000000)
        (assert-eq ((repeated2 square 2) 5) 625)))

(test "repeated3"
      (lambda ()
        ;; repeated(x ↦ x + 1, n) = x ↦ x + n
        (assert-eq ((repeated3 inc 0) 10) 10)
        (assert-eq ((repeated3 inc 1) 10) 11)
        (assert-eq ((repeated3 inc 2) 10) 12)
        (assert-eq ((repeated3 inc 3) 10) 13)
        ;; repeated(x ↦ x^2, n) = x ↦ x^(2^n)
        (assert-eq ((repeated3 square 0) 10) 10)
        (assert-eq ((repeated3 square 1) 10) 100)
        (assert-eq ((repeated3 square 2) 10) 10000)
        (assert-eq ((repeated3 square 3) 10) 100000000)
        (assert-eq ((repeated3 square 2) 5) 625)))
