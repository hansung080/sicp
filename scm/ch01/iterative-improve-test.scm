(load "../common/math.scm")
(load "../common/testing.scm")
(load "iterative-improve.scm")

(define (sqrt0 x)
  (define (good-enough? guess next-guess)
    (= guess next-guess))
  (define (improve guess)
    (average (/ x guess) guess))
  ((iterative-improve good-enough? improve) 1.0))

(define (fixed-point0 f initial-guess)
  (define tolerance 0.00001)
  (define (good-enough? guess next-guess)
    (< (abs_ (- guess next-guess)) tolerance))
  ((iterative-improve good-enough? f) initial-guess))

(test "sqrt0"
      (lambda ()
        ;; Test for ordinary numbers.
        (assert-eq (sqrt0 0) 0.0)
        (assert-eq (sqrt0 1) 1.0)
        (assert-eq (sqrt0 2) 1.414213562373095)
        (assert-eq (sqrt0 3) 1.7320508075688772)
        (assert-eq (sqrt0 4) 2.0)
        (assert-eq (sqrt0 5) 2.23606797749979)
        (assert-eq (sqrt0 6) 2.449489742783178)
        (assert-eq (sqrt0 7) 2.6457513110645907)
        (assert-eq (sqrt0 8) 2.82842712474619)
        (assert-eq (sqrt0 9) 3.0)
        (assert-eq (sqrt0 10) 3.162277660168379)
        (assert-eq (sqrt0 (+ 100 37)) 11.704699910719626)
        (assert-eq (sqrt0 (+ (sqrt0 2) (sqrt0 3))) 1.773771228186423)
        (assert-eq (square (sqrt0 1000)) 1000.0)
        ;; Test for very small and large numbers.
        (assert-eq (sqrt0 0.000001) 0.001)
        (assert-eq (sqrt0 10000000000000000000000000000000000000000000000000000000000000000) 1e+32)))

(test "fixed-point0"
      (lambda ()
        (assert-eq (fixed-point0 cos 1.0) 0.7390822985224023)
        (assert-eq (fixed-point0 (lambda (x) (+ (sin x) (cos x))) 1.0) 1.2587315962971173)))
