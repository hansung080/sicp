(load "../ch01/expt.scm")
(load "../ch01/newton-method.scm")
(load "../ch01/repeated.scm")

(define (average-damp f)
  (lambda (x) (average (f x) x)))

(define (weighted-average x y)
  (/ (+ x (* 2 y)) 3))

(define (weighted-average-damp f)
  (lambda (x) (weighted-average (f x) x)))

(define (fixed-point-of-transform f transform guess)
  (fixed-point (transform f) guess))

(define (sqrt-ad x)
  (fixed-point-of-transform (lambda (y) (/ x y))
                            average-damp
                            1.0))

;; The Newton transform is known to converge to a fixed point faster than average damping, but our test cases show
;; almost no difference in convergence speed. The Newton transform causes a termination failure due to a numerical
;; derivative using finite differences for zero and very large numbers.
(define (sqrt-nt x)
  (fixed-point-of-transform (lambda (y) (- x (square y)))
                            newton-transform
                            1.0))

(define sqrt_ sqrt-ad)

(define (cbrt-ad x)
  (fixed-point-of-transform (lambda (y) (/ x (square y)))
                            weighted-average-damp
                            1.0))

(define (cbrt-nt x)
  (fixed-point-of-transform (lambda (y) (- x (cube y)))
                            newton-transform
                            1.0))

(define cbrt cbrt-ad)

(define (nth-root-ad x n)
  (fixed-point-of-transform (lambda (y) (/ x (expt_ y (- n 1))))
                            (repeated average-damp (floor_ (log n 2)))
                            1.0))

(define (nth-root-nt x n)
  (fixed-point-of-transform (lambda (y) (- x (expt_ y n)))
                            newton-transform
                            1.0))

(define nth-root nth-root-ad)
