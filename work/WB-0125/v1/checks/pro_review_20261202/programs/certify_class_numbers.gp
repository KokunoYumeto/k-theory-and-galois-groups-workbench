\\ New current-run certificate: no reliance on a provisional GRH class group.
default(parisize, 64000000);
polys = [x^2-229,x^2-257,x^2-401,x^3-11*x^2-14*x-1];
wanted = [3,3,5,4];
for(i=1,#polys, B=bnfinit(polys[i],1); c=bnfcertify(B); if(c!=1 || B.no!=wanted[i],error("class-number certificate mismatch")); print([polys[i],B.disc,B.no,B.cyc,c]));
quit;
