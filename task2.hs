factorial :: Integer -> Integer
factorial n = if n == 0
              then 1
              else n * factorial (n - 1)

main :: IO ()
main = do
    print (factorial 5)   -- 120
    print (factorial 10)  -- 3628800
    print (factorial 0)   -- 1