(load "../ch01/compose.scm")

;; Repeated
;;
;;   repeated(f, n) = x ↦ f^n(x)
;;                  = x ↦ f(f(...f(x)))
;;                    (n is the number of compositions of f such that n > 0)
;;
;; Recursive Process
(define (repeated1 f n)
  (if (= n 1)
      f
      (compose f (repeated1 f (- n 1)))))

;; Iterative Process
(define (repeated2 f n)
  (define (iter g i)
    (if (= i n)
        g
        (iter (compose f g)
              (+ i 1))))
  (iter f 1))

(define repeated repeated2)
