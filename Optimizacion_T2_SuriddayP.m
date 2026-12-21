clear %Limpiamos la memoria.
%Indicar valores para "x" y "y"
x = [4.0, 4.2, 4.3, 4.7, 4.1, 5.5, 5.9, 6.3, 6.5, 7.1];
y = [102.056, 113.018, 130.011, 142.005, 167.053, 195.014, 224.087, 256.073, 299.050, 326.072];

%Se "hace" la curva que pasa por los puntos (datos que pusimos (x,y))
ps = linspace(min(x), max(x), 100);
int = interp1(x, y, ps, "spline");

%Regresión Lineal 
% (Sumas de escalares (x,y,x^2,xy), solución analítica (a0,a1), evaluación 
% (p1)y errores(MSE1 y RMSE1))

%Creación de x^2, xy
x2 = x.*x;
xy = x.*y;

m = length(x);%Tamaño del arreglo (en este caso 10)
%Sumas
sum_x = sum(x);
sum_y = sum(y);
sum_x2 = sum(x2);
sum_xy = sum(xy);
%Solución analítica
a0 = (sum_y*sum_x2-sum_xy*sum_x) / (m*sum_x2-sum_x^2)
a1 = (m*sum_xy-sum_x*sum_y) / (m*sum_x2-sum_x^2)
%Evaluación
p1 = a1.*x+a0
%Errores
r1 = y-p1;
E1 = sum(r1.*r1)
MSE1 = E1/m
RMSE1 = sqrt(MSE1)
y_bar = y-mean(y);
%Coeficiente de determinación para regresión lineal
R21 = 1 - sum(r1.*r1)/sum(y_bar.*y_bar)


%Polinomial Grado 2
% (Acumulación de sumas para matriz 3x3 (A, B), solución de coeficienetes 
% usando linsolve(A,B), evaluación (p2) y errores (MSE2, RMSE2, R22))

%Creación de x^3, x^4, yx^2, Sumas nuevas 
x3 = x2.*x;
x4 = x3.*x;
x2y = x2.*y;
sum_x3 = sum(x3);
sum_x4 = sum(x4);
sum_x2y = sum(x2y);
%Se hace la matriz 3x3
A = [m, sum_x, sum_x2;
    sum_x, sum_x2, sum_x3;
    sum_x2, sum_x3, sum_x4];
B = [sum_y; sum_xy; sum_x2y];
%Solución
sol2 = linsolve(A,B)
%Evaluación
p2 = sol2(1,:)+x*sol2(2,:)+x2*sol2(3,:)
%Errores
r2 = y-p2
E2 = sum(r2.*r2)
MSE2 = E2/m
RMSE2 = sqrt(MSE2)
%Coeficiente de determinación para polinomio grado 2
R22 = 1 - sum(r2.*r2)/sum(y_bar.*y_bar)

%Polinomial Grado 3
%(Acumulación de sumas para matriz 4x4 (A, B), solución de coeficientes 
% usando linsolve(A,B), evaluación (p3) y errores (MSE3, RMSE3, R23)

%Creación x^5, x^6, yx^3, Sumas nuevas
x5 = x4.*x;
x6 = x5.*x;
x3y = x3.*y;
sum_x5 = sum(x5);
sum_x6 = sum(x6);
sum_x3y = sum(x3y);
%Matriz 4x4
A = [m, sum_x, sum_x2, sum_x3;
    sum_x, sum_x2, sum_x3, sum_x4;
    sum_x2, sum_x3, sum_x4, sum_x5;
    sum_x3, sum_x4, sum_x5, sum_x6];
B = [sum_y; sum_xy; sum_x2y; sum_x3y];
%Solución
sol3 = linsolve(A,B)
%Evaluación
p3 = sol3(1,:)+x*sol3(2,:)+x2*sol3(3,:)+x3*sol3(4,:)
%Errores
r3 = y-p3
E3 = sum(r3.*r3)
MSE3 = E3/m
RMSE3 = sqrt(MSE3)
%Coeficiente de determinación para polinomio grado 3
R23 = 1 - sum(r3.*r3)/sum(y_bar.*y_bar)

%Exponencial
%Aplicamos logaritmo en Y (ln(y)) para volverlo lineal, resolvemos la matriz 
% 2x2 usando linsolve, evaluación usando exponencial  (para quitar el log()) 
% (p4) y errores (MSE4, RMSE4, R24)

%Aplicación de log para resolverlo
ln_x = log(x)
ln_y = log(y)
%Sumas nuevas, creación de xlny, lnxlny, lnx^2
xlny = x.*ln_y
lnxlny = ln_x.*ln_y
ln_x2 = ln_x.*ln_x
sum_lny = sum(ln_y)
sum_lnx = sum(ln_x)
sum_lnxlny = sum(lnxlny)
sum_lnx2 = sum(ln_x2)
sum_xlny = sum(xlny)
%Matriz 2x2
A = [m, sum_x;
    sum_x, sum_x2]
B = [sum_lny; sum_xlny]
%Solución y Evaluación. 
sol4 = linsolve(A,B)
p4 = exp(sol4(1,:)+sol4(2,:)*x);
%Errores
r4 = y-p4
E4 = sum(r4.*r4)
MSE4 = E4/m
RMSE4 = sqrt(MSE4)
%Coeficiente de determinación para exponencial
R24 = 1 - sum(r4.*r4)/sum(y_bar.*y_bar)

%Potencia
%(Aplicamos logaritmos a "x" y "y" (ln(x), ln(y)), resolvemos la matriz 2x2 
% usando linsolve, evaluación usando exponencial (para quitar el log()) 
% (p5) y errores (MSE5, RMSE5, R25).

%Matriz 2x2
A = [m, sum_lnx;
    sum_lnx, sum_lnx2]
B = [sum_lny; sum_lnxlny]
%Solución y evaluación
sol5 = linsolve(A,B)
p5 = exp(sol5(1,:) + sol5(2,:)*ln_x);
%Errores
r5 = y-p5
E5 = sum(r5.*r5)
MSE5 = E5/m
RMSE5 = sqrt(MSE5)
%Coeficiente de determinación para potencial
R25 = 1 - sum(r5.*r5)/sum(y_bar.*y_bar)


%Vemos los resultados (Esto genera la gráfica, mostrando los puntos, la
%curva que pasa por todos los puntos (interpolación spline), y todas las 
% curvas de regresiones (lineal, polinomial grado 2 y 3, exponencial y potencia).
RGB = orderedcolors("glow");
plot(ps,int,'-','LineWidth', 1.3)
grid on
hold on
scatter(x, y, 70, '*')
plot(x,p1,'--',LineWidth=1.3)
plot(x,p2,'--',LineWidth=1);
plot(x,p3,'-.',LineWidth=1);
plot(x, p4, '--', 'LineWidth', 1.3);
plot(x, p5, ':', 'LineWidth', 1);

legend('Interpolación', 'Datos','Lineal', 'Poli 2', 'Poli 3', 'Exp', 'Potencia', 'Location', 'southeast');
%legend('Interpolación', 'Datos','Lineal', 'Poli 2', 'Poli 3', 'Location', 'southeast');
xlabel('X-axis');
ylabel('Y-axis');
title('Ajustes Varios');

