;; Double
;;
;;   double(f) = f^2
;;             = f ∘ f
;;             = x ↦ f^2(x)
;;             = x ↦ f(f(x))
;;
(define (double f)
  (lambda (x) (f (f x))))
