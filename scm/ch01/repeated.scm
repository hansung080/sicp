(load "../common/math.scm")
(load "../ch01/compose.scm")

;; Repeated
;;
;;   repeated(f, n) = f^n
;;                  = f ∘ f ∘ ... ∘ f
;;                  = x ↦ f^n(x)
;;                  = x ↦ f(f(...f(x)))
;;                    (n is the number of occurrences of f, where n >= 0)
;;
;; Recursive Process with `compose`
(define (repeated1 f n)
  (if (= n 0)
      identity
      (compose f (repeated1 f (- n 1)))))

;; Iterative Process with `compose`
(define (repeated2 f n)
  (define (iter g i)
    (if (= i n)
        g
        (iter (compose f g)
              (+ i 1))))
  (iter identity 0))

;; Iterative Process without `compose`
(define (repeated3 f n)
  (define (iter x i)
    (if (= i n)
        x
        (iter (f x)
              (+ i 1))))
  (lambda (x) (iter x 0)))

(define repeated repeated3)
