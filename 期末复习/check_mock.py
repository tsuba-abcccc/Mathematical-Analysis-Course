"""核对模拟试卷的全部答案.
运行: uv run --with sympy --with mpmath python check_mock.py
每一项打印 "题号  计算结果  试卷答案  OK/!!"."""
from sympy import *
import mpmath as mp

x, t, u, n, y = symbols('x t u n y', real=True)
bad = []


def chk(name, got, want):
    ok = simplify(got - want) == 0
    print(f'{name:8s} {str(simplify(got)):40s} {str(want):30s} {"OK" if ok else "!!"}')
    if not ok:
        bad.append(name)


def num(name, got, want, tol=1e-9):
    ok = abs(float(got) - float(want)) < tol
    print(f'{name:8s} {float(got):<40.12f} {float(want):<30.12f} {"OK" if ok else "!!"}')
    if not ok:
        bad.append(name)


# ---------------- 一、选择题 ----------------
# 一1  f = (x^2-x)/(|x|(x^2-1)), 间断点 0, 1, -1. 答案 C.
f = (x**2 - x) / (Abs(x) * (x**2 - 1))
L0m, L0p = limit(f, x, 0, '-'), limit(f, x, 0, '+')
L1 = limit(f, x, 1)
Lm1m, Lm1p = limit(f, x, -1, '-'), limit(f, x, -1, '+')
print('一1', L0m, L0p, L1, Lm1m, Lm1p)
types = {0: 'jump' if L0m != L0p and L0m.is_finite and L0p.is_finite else '?',
         1: 'removable' if L1.is_finite else '?',
         -1: 'infinite' if not Lm1m.is_finite or not Lm1p.is_finite else '?'}
opts = {'A': types[0] == 'removable' and types[1] == 'removable',
        'B': types[0] == 'jump' and types[-1] == 'removable',
        'C': types[0] == 'jump' and types[1] == 'removable',
        'D': types[1] == 'removable' and types[-1] == 'jump'}
print('一1 正确选项', [k for k, v in opts.items() if v])
if [k for k, v in opts.items() if v] != ['C']:
    bad.append('一1')

# 一2  f 在 0 连续, lim f/(1-cos x) = 2. 取满足条件的几个例子, 看哪个选项总成立. 答案 D.
for g in [x**2, x**2 + x**3, x**2 + x**4, 2 * (1 - cos(x))]:
    assert limit(g / (1 - cos(x)), x, 0) == 2
    d0 = limit(g / x, x, 0)          # f'(0)
    print('一2 例', g, " f'(0) =", d0)
# 一般证明见解答: f(0)=0; f'(0)=lim f/(1-cos x)*(1-cos x)/x = 2*0 = 0; 附近 f>0, 极小.
print("一2 (1-cos x)/x ->", limit((1 - cos(x)) / x, x, 0))

# 一3  倒圆锥: 深 6, 上口半径 3. 深度 x 处半径 (6-x)/2, 提升 x. 答案 27 pi rho g (A).
W = integrate(pi * ((6 - x) / 2)**2 * x, (x, 0, 6))
chk('一3', W, 27 * pi)
print('一3 错误做法 (半径 x/2):', integrate(pi * (x / 2)**2 * x, (x, 0, 6)))

# 一4  直线 {x-z=1, 2x+y=3} 与平面 2x-y-z=5 的夹角. 答案 pi/6 (B).
n1, n2, nn = Matrix([1, 0, -1]), Matrix([2, 1, 0]), Matrix([2, -1, -1])
s = n1.cross(n2)
sinphi = abs(s.dot(nn)) / (s.norm() * nn.norm())
print('一4 s =', list(s))
chk('一4', asin(sinphi), pi / 6)
print('一4 误用 cos 公式得', acos(sinphi))

# ---------------- 二、填空题 ----------------
# 二1  f = int_0^{sin 2x} e^{t^2} dt (x>0), e^{ax}-b (x<=0) 在 0 处可导. 答案 a+b = 3.
a_, b_ = symbols('a_ b_', real=True)
# 连续: x->0+ 时积分 -> 0, f(0) = 1 - b  =>  b = 1
num('二1 右极限', mp.quad(lambda s: mp.e**(s**2), [0, mp.sin(2 * mp.mpf('1e-8'))]), 0, 1e-7)
bval = solve(Eq(exp(a_ * 0) - b_, 0), b_)[0]
chk('二1 b', bval, 1)
# 左导数: lim_{x->0-} (e^{ax}-1)/x = a
chk("二1 f'_-", limit((exp(a_ * x) - 1) / x, x, 0, '-'), a_)
# 右导数: 洛必达后 e^{sin^2 2x} * 2cos 2x -> 2; 再用数值积分直接算差商
chk("二1 f'_+", limit(exp(sin(2 * x)**2) * 2 * cos(2 * x), x, 0, '+'), 2)
for h in ['1e-3', '1e-5']:
    hh = mp.mpf(h)
    print('二1 差商 h =', h, mp.quad(lambda s: mp.e**(s**2), [0, mp.sin(2 * hh)]) / hh)
num("二1 f'_+数值", mp.quad(lambda s: mp.e**(s**2), [0, mp.sin(2 * mp.mpf('1e-7'))]) / mp.mpf('1e-7'), 2, 1e-6)
chk('二1 a+b', 2 + bval, 3)

# 二2  弧长 y = x^2/8 - ln x, 1<=x<=e
yy = x**2 / 8 - log(x)
print('二2 1+y\'^2 - (x/4+1/x)^2 =', simplify(1 + diff(yy, x)**2 - (x / 4 + 1 / x)**2))
chk('二2', integrate(x / 4 + 1 / x, (x, 1, E)), (E**2 + 7) / 8)
num('二2数值', mp.quad(lambda s: mp.sqrt(1 + (s / 4 - 1 / s)**2), [1, mp.e]), (mp.e**2 + 7) / 8)

# 二3  xy + ln y = 1 在 (1,1) 处的曲率
F = x * y + log(y) - 1
assert F.subs({x: 1, y: 1}) == 0
yp = -diff(F, x) / diff(F, y)
ypp = (diff(yp, x) + diff(yp, y) * yp)
y1, y2 = yp.subs({x: 1, y: 1}), simplify(ypp.subs({x: 1, y: 1}))
print("二3 y'(1) =", y1, " y''(1) =", y2)
chk('二3', abs(y2) / (1 + y1**2)**Rational(3, 2), sqrt(5) / 5)
# 用显式解核对: x = (1 - ln y)/y, 视 x 为 y 的函数
X = (1 - log(y)) / y
k_param = Abs(diff(X, y, 2)) / (1 + diff(X, y)**2)**Rational(3, 2)
chk('二3参数', k_param.subs(y, 1), sqrt(5) / 5)

# 二4  lim (1/n^2)(e^{1/n} + 2e^{2/n} + ... + n e^{n/n}) = int_0^1 x e^x dx = 1
chk('二4', integrate(x * exp(x), (x, 0, 1)), 1)
for m in [10**3, 10**5]:
    v = mp.fsum(k * mp.e**(mp.mpf(k) / m) for k in range(1, m + 1)) / m**2
    print('二4 n =', m, v)

# 二5
chk('二5', integrate(Abs(x) / (1 + x**2), (x, -2, 2)), log(5))
num('二5数值', mp.quad(lambda s: (s**5 * mp.cos(s) + abs(s)) / (1 + s**2), [-2, 0, 2]), mp.log(5))

# 二6  f'(e^x) = 1 + x, f(1) = 0  =>  f(x) = x ln x
fx = x * log(x)
chk('二6a', diff(fx, x).subs(x, exp(t)).simplify(), 1 + t)
chk('二6b', fx.subs(x, 1), 0)

# ---------------- 三、综合题 ----------------
# 三1
f = (exp(x) - 1 - x - x**2 / 2) / (x * (1 - cos(x)))
chk('三1(1)', limit(f, x, 0), Rational(1, 3))
g = exp(x) - 1 - x - x**2 / 2
for k in [-3, -2, -1, 1, 2, 3]:
    val = g.subs(x, 2 * k * pi)
    assert val.evalf() != 0
    print('三1(2) 分子在 2k pi 处', k, N(val, 6), ' 单侧极限', limit(f, x, 2 * k * pi, '+'), limit(f, x, 2 * k * pi, '-'))

# 三2
X = atan(t)
Y = integrate(log(1 + u**2), (u, 0, t))
dydx = simplify(diff(Y, t) / diff(X, t))
d2 = simplify(diff(dydx, t) / diff(X, t))
chk('三2 y(1)', Y.subs(t, 1), log(2) - 2 + pi / 2)
chk("三2 y'(1)", dydx.subs(t, 1), 2 * log(2))
chk('三2 d2', d2, 2 * t * (1 + t**2) * (1 + log(1 + t**2)))
chk("三2 y''(1)", d2.subs(t, 1), 4 * (1 + log(2)))

# 三3  f = x e^{2/x}
f = x * exp(2 / x)
chk("三3 f'", diff(f, x), exp(2 / x) * (x - 2) / x)
chk("三3 f''", diff(f, x, 2), 4 * exp(2 / x) / x**3)
chk('三3 极小值', f.subs(x, 2), 2 * E)
print('三3 x->0+', limit(f, x, 0, '+'), ' x->0-', limit(f, x, 0, '-'))
for d in [oo, -oo]:
    kk = limit(f / x, x, d)
    bb = limit(f - kk * x, x, d)
    print('三3 x->', d, ' k =', kk, ' b =', bb)
    if (kk, bb) != (1, 2):
        bad.append('三3渐近线')

# 三4  证明题: 用一个具体函数验证结论可以实现 (f = x^2: eta 满足 eta^2 = 1 - eta)
fe = x**2
eta = [r for r in solve(fe - (1 - x), x) if 0 < r < 1][0]
a1 = fe.subs(x, eta) / eta                 # f'(xi1)
a2 = (1 - fe.subs(x, eta)) / (1 - eta)     # f'(xi2)
chk('三4', a1 * a2, 1)

# 三5
fl, fr = 2 * t + 1, t * exp(t)
F_left = integrate(fl, (t, -1, x))
F_right = integrate(fl, (t, -1, 0)) + integrate(fr, (t, 0, x))
chk('三5 左', F_left, x**2 + x)
chk('三5 右', F_right, (x - 1) * exp(x) + 1)
chk('三5 F(0)', F_right.subs(x, 0) - F_left.subs(x, 0), 0)
chk("三5 F'_-(0)", limit((F_left - 0) / x, x, 0, '-'), 1)
chk("三5 F'_+(0)", limit((F_right - 0) / x, x, 0, '+'), 0)
cands = {-1: F_left.subs(x, -1), Rational(-1, 2): F_left.subs(x, Rational(-1, 2)), 0: 0, 1: F_right.subs(x, 1)}
print('三5 候选点', cands)
chk('三5 最小', min(cands.values()), Rational(-1, 4))
chk('三5 最大', max(cands.values()), 1)

# 三6
chk('三6(1)', integrate(log(x) / (1 + x)**2, (x, 1, oo)), log(2))
G = -log(x) / (1 + x) + log(x) - log(1 + x)          # 原函数
chk("三6(1) G'", diff(G, x), log(x) / (1 + x)**2)
print('三6(1) G(+oo) =', limit(G, x, oo), ' G(1) =', G.subs(x, 1))
I2 = integrate((1 - x)**Rational(-2, 3), (x, 0, 1)) + integrate((x - 1)**Rational(-2, 3), (x, 1, 2))
chk('三6(2)', I2, 6)

# 三7  y = sqrt(x-1), 过原点的切线
a = symbols('a', positive=True)
sol = solve(Eq(sqrt(a - 1) / a, 1 / (2 * sqrt(a - 1))), a)
print('三7 切点横坐标', sol)
chk('三7 面积', integrate((y**2 + 1) - 2 * y, (y, 0, 1)), Rational(1, 3))
chk('三7 面积(对x)', integrate(x / 2, (x, 0, 2)) - integrate(sqrt(x - 1), (x, 1, 2)), Rational(1, 3))
Vx = pi * integrate((x / 2)**2, (x, 0, 2)) - pi * integrate(x - 1, (x, 1, 2))
chk('三7 Vx', Vx, pi / 6)
Vy = pi * integrate((y**2 + 1)**2 - (2 * y)**2, (y, 0, 1))
chk('三7 Vy', Vy, 8 * pi / 15)
Vy_shell = 2 * pi * (integrate(x * x / 2, (x, 0, 2)) - integrate(x * sqrt(x - 1), (x, 1, 2)))
chk('三7 Vy柱壳', Vy_shell, 8 * pi / 15)

print()
print('全部通过' if not bad else f'有问题: {bad}')
