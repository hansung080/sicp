(define (iterative-improve good-enough? improve)
  (define (try guess)
    (let ((next-guess (improve guess)))
      (if (good-enough? guess next-guess)
          next-guess
          (try next-guess))))
  (lambda (initial-guess) (try initial-guess)))
