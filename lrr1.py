def f(x): 
    return x**4 - 2*x - 4

def df(x):
    return 4*x**3 - 2

# 1. Отделение корней
def isolate_roots(a, b, step, f):
    intervals = []
    n_steps = int((b - a) / step)
    for i in range(n_steps):
        lg = a + i * step
        rg = a + (i + 1) * step
        if f(lg) * f(rg) <= 0:
            intervals.append((lg, rg))
    return intervals

# 2. Метод простой итерации
def phi_pos(x): return (2*x + 4)**0.25
def phi_neg(x): return -(2*x + 4)**0.25

def simple_iteration(phi, x0, eps=0.01):
    x_curr = x0
    while True:
        x_next = phi(x_curr)
        if abs(x_next - x_curr) < eps:
            return x_next
        x_curr = x_next

# 3. Метод Ньютона
def newton(x0, eps=0.01):
    x_curr = x0
    while True:
        x_next = x_curr - f(x_curr) / df(x_curr)
        if abs(x_next - x_curr) < eps:
            return x_next
        x_curr = x_next

# === ЗАПУСК ===
intervals = isolate_roots(-3, 3, 0.1, f)
print("Найденные интервалы:", intervals)

for a, b in intervals:
    x0 = (a + b) / 2  # Берем середину как начальное приближение
    
    # Выбираем нужную функцию итерации в зависимости от знака корня
    phi = phi_pos if x0 > 0 else phi_neg 
    
    root_iter = simple_iteration(phi, x0)
    root_newton = newton(x0)
    
    print(f"Интервал [{a}, {b}]:")
    print(f"  Метод простой итерации: {root_iter:.4f}")
    print(f"  Метод Ньютона:          {root_newton:.4f}")