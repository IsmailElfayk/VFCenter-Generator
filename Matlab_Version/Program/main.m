close all;
clc;
addpath('Functions');
addpath('../Routines')   

m = mesh_reader();

A = orth_matrix(m);
[B,b] = mem_matrix(m);
b;
%-------
% resolution de systeme 

n = size(B, 2);   % nombre de variables
f = zeros(n, 1);  % minimiser 0, juste pour faisabilité

beq = zeros(size(A, 1), 1);  % si A x = 0
eps = 0.01;
b_eps = b - eps;
disp('Resolving Sytem ...');
%save('data.mat', 'B', 'b_eps', 'A', 'beq', 'f', '-v7');

%disp('Data saved');


 disp('Solution x =');
 x = linprog_python(f, B, b-eps , A, beq)'
 n = length(x);
 C = [x(1:n/2) x(n/2+1:n)];
 m.centre = C;
 mesh_drawer(m, 0)
 
         %% Generate Center File
         center_path = fullfile("../Mesh", sprintf('New_Center'));
         fid = fopen(center_path, 'w');
         assert(fid ~= -1, 'Failed to open center file');
         fprintf(fid, 'Centers:\n');
         fprintf(fid, matrix2str(C));
         fclose(fid);
