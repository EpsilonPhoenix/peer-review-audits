# One-dimensional illustration of the descent-direction condition, using paper constants:
# target centre 10 (paper fixes targets at (10,10)), start 3 units away (paper radius 3),
# first learning rate eta=0.1, and non-overlap case IoU=0 so (2-IoU)=2.
# The paper defines nabla as the gradient of the loss and calls the procedure gradient descent.
target = 10.0
x0 = 13.0
eta = 0.1
factor = 2 - 0.0
def loss(x):
    return (x - target) ** 2
grad = 2 * (x0 - target)
x_plus = x0 + eta * factor * grad   # update exactly as written in the paper (+ gradient)
x_minus = x0 - eta * factor * grad  # gradient-descent update (- gradient)
print(f"start x={x0:.1f} loss={loss(x0):.2f} gradient={grad:.1f}")
print(f"written +gradient step: x={x_plus:.1f} loss={loss(x_plus):.2f} (loss {'increases' if loss(x_plus)>loss(x0) else 'decreases'})")
print(f"descent -gradient step: x={x_minus:.1f} loss={loss(x_minus):.2f} (loss {'increases' if loss(x_minus)>loss(x0) else 'decreases'})")
