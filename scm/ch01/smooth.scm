(load "../ch01/repeated.scm")

;; Smooth
;;
;;   smooth(f) = x ↦ {f(x - Δx) + f(x) + f(x + Δx)} / 3
;;
(define (smooth f)
  (define dx 0.00001)
  (lambda (x)
    (average (f (- x dx))
             (f x)
             (f (+ x dx)))))

;; N-Fold Smooth
;;
;;   smooth-nth(f, n) = smooth^n(f)
;;                    = (smooth ∘ smooth ∘ ... ∘ smooth)(f)
;;                    = x ↦ smooth^n(f)(x)
;;                    = x ↦ smooth(smooth(...smooth(f)(x)))
;;                      (n is the number of occurrences of smooth, where n >= 0)
;;
(define (smooth-nth f n)
  ((repeated smooth n) f))
