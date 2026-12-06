"""The World in One Day -- Saturday 5 December 2026.

Draws a 1024x1024 newspaper front page summing up the world's news of
Saturday 5 December 2026 (UTC day), using only the Python standard
library. All text is rendered from a small baked 1-bit glyph blob
(Playfair Display Bold) decoded below; the PNG is written with zlib
and struct. No network, no Pillow, no files besides the bundled font.
"""
import base64
import os
import struct
import zlib

BLOB = "c-qx^e{dVsx#$sVYb9CQwH<=ZT%k>e7TQ9=AwXoJXhQ=8T7IOI7U<ju4k<QmA(3N<Wh`rzdLHVX;YNM`v@jU!y}5Jmzn44AG+}Tfsp>@SeYsX=?jM&<g0;Hp%T8Y%YZVb|6|MKY?>k4%5BlcK`{TZuSINoQbH4MP@Ar?hwvTKh<OV`~<O_mVAQt^YF7G3^x<xl>-$Cid9)Nt&?Q@gX4(fC|)B@<2JU)@MURt-Ucr=+@N%_caUXPbpTCPGjS{>W=k=t+Z+(0ZFkiRVS38Z!Rg%hi=?<;Kb-Y?Ex2FO=?J-x)5pzBEe4n}dLOh@uCyHgMZ;%orM*Lr(;iA{0wF5w1Pgv0Od@$?XD$8C@Q#z#g(x0_s^JA2|#8MbWiarcnRYvYG~<epx4FS$&YDIn}XN|!gzHM76-k$c@DO!`aFP7N^bW1!YA|MdPjAGzP{aT9BFIZEk@kL>Kljr7d;cHkq-K(qBlI_LPvD9$c-=BQ=#`^W==TOgNh8C0`N5ZU7=J`!;wXSb|{f<R`s*y|>p4U3?xQ3k12S9F-Dy<X6QvwmdY?J*zO<Mnz;TM1WkXE&UUpCn+zgC37at>JJal6Z2t?jv6pJtC;~_a7P;&H^iY*;K1%q{v*(M;`KcJODj30iQ!4`okjf4ZBN!`(DyV9${i^{9<M1A0j@o&x5$h^?%pv=g$N5QHD&%$CJtNaq1(FF-5PBqdvdU<LjYTYkGQm)knU`5S>Gbcp`ZSHa^adZM-#n;Ab#<!iV0_Trg%FEqmc(VDd@E<l2Q!>rc(5k37ZbBn|u^-Tj=&Pd}bMGaUDkZ+U!I!I~!f$kU9Tedtgk@#<lq@NGs<%Q+5O;~923b=t+W6!nqs@M-zycm4HyF#RsmU+d!0*CUbeu#Y_3=kZaC(%)9pqBSk)V5;ZX@oRP>9!a2zp9g+m%Y{ZQEropKdyE>LJwCYtv|n(eV{N~XLQ}rzzQIihHGO0Z!>9ErTRp(Gbn2%%0C>sm1?*ZTM=AZlM-DQ-)LP{wANf851*a+1D9HUXcUg*{@m^HDwy`#~=pz%%-6&n^Y=F40Fn0KXKJo*>gJFx0KkV@d)EZwKA3x+HKkDwHojQPCy}Ii)uiJ}<;RhV#5DTD<PODx4|2@oHv$N6K(0wGv$vPdn2F^0cX8>xHedGw|wY>~{Px0psYWc|Pz&CAAES=td-bdbGry(KG!%<KQy-ZImjsTr$uiFEY^=!Fz0F)AE3Zq5{6*lAc@QvHcVIO&uA8sSBvmhX`j;^h(P54NH<&v|n{o*WWe2ziZ)~46id?YFMh>$ZZG{p&_M<6yNqHSB;J#JVv;qgXqj~5;xs}MitKLN)t;1TO<YvYfs`N^%!BkqkjcRH`U0>Ced0g+q^YqVZbDwH;gDL?s=x6ez~CpS*KSI*~?v#*_K<o)EfK3^Yc?XLgwM2@y|xt6WX!|LtKIp{W|^W~mE4_V)N2&9<m_mi)%>GH(%^wCu~^sDF+kZY;Un7f1da{sn{jT?GkdS?$v<E)+cldo+`<A=P+lck^B-RtWit>L%Fw-5gs03#mJL)ytT2&1)xpKQl`)^05ryL3OfN5p(PcXG1yVh*<MK(g&lZ812t0?>O!oDPrF%9Wgd*iY_b;Mw|;HMwm1$^9Z0fZ$}Q4t|q}`N>W<B(XMaAKzXI!Zgg_b7z}Ig|=*17!|!DQ0wHhdO9-ZClB;MnryF)9Rgardb~aC`TQO~iHIU>lsct?o(Hyed)yv!*>N0#%7`+c84uHUaH?WiTBo!W{&8>;l)R^}4^%IwZ_ed5PB`^T_F4ZP3-&$e^?GP4D2d{)YVC#Nbx_pTJzfuKIn&cgZF*XB{A8~eQcg=9UHa?0#J>N0UXuXtAs^)877ZGs%To)+=s5@09_ENgl8J<NWSaWPBPdzRxzI7n3t`Jo_IZ8Y&4aY8p&bXLM}1x&9CQv2(%_(F3d}x+X}{IMDPVo0x37ot+0;ot`KFgq{#cRIwT4}%!13cAq+`Y4GsOr$(dPwe8}-rpZo|&~{K%m?=<-R1*jieA>hCYkM2^>h_)|U~5La(m+jYEla&6bLCc@(WP5Gyj@mLHP_?FLq{jL{VcF0ej_ToOe>;1A(YoB9`e4E);t7KdM)-ovA_8E2-J^Su3d?HCd`3^_=XkmF`$Gc}%qd@Pw%mkg23+03V&5VVEu=H%e>!+<&=c9#Hy4MMrE#c%a=;b+v+?vT|<_o5^f)t+z(P@h|-%Lh=!C=%+zQ=S<bCb2qf1+T#7nm=PG)=<X<V8^s32{*nYYd7O#Pk?jKft!JOozw5go3PBi)ja!VDmxNf@o0FTLAt(1BZgU5bW4~^73`yaW|ek*E)6Jt>GH*J%QT++A^{^V*_I36>O5$bzOHHi1anE*bg`}ht7}J{gA8uJ#>BgFq*(mespE?s%6`_`BlDod>l8w)+hEscvXJ?@y_uJpQ2!gJQxa&bLh|^+<llu##|+r+^B%0F&1ug<Kv?jDly<?lFc;$(@Gl5dW4BWTb~@v!0stF>-^(lP6NSS@AZN!PMtDF%W*$>gVR9?9L-OTf(mKd`QyLV(r&<<_K9BFZdFdS9rbu^#82W(#k5^5F%{218li1^0k+>12R`29bpN!V<v?Y#paQZ!Jq`+)_Cq=k2;>sh3b5!L1DzkAI64l=IO*y2kj^Y!K`Wl<=@m!^OzPjZh39!2mbcy5*VBh79VSHT=5z^iI-GNfVh6J>ky}}G4E8DKGcD_b=WxRpJ(7ofHax7+%a@aCrBb2xutdJ(3;4)qWJP^1aaK*`qsqU0_*%A@lE`g=z5uxtZMG_>rdo8mnS0-+HAmJZ$nbs0{(oiUzuYVLkk4*jz`PMQf@2c-3R@`+8{yMa3u`aIp0A31P*FxZv|fLkFswURAVCmOj3iiqY~Mp1dQ>7`6MMyO`zVpSdIVgCQ}6EW>m`>wrw<Oi{m6(!MtB##>!h7jZ#kEc$aXh&*v%4T>QfTAht;&iN+=jkI*vqkpvziwC#Q@;F|!+FxEH<9@&|(vfQN!XiQFglK@*W^ughoC((Wb@zu(j6A(x~`JmyfSD_T+_"
BLOB += "J4GM1M|7l`_J?D@R+#NcCXXf)QLSzmuxFIFbZao9$xtLFK?%SHhmMI<f)e0k&u)6ZL?SE$i1K1kOqoF@@oujOT`?tUo@*+~w&)Qt)u<IyY)KXUpiWvjIcfNZNuvtJ+7s~m$-1l;{`RxV-+y}OzbF6Ishodxcua%s5Bhvwy6zW`=?PUXwHNnpm=gIqEJ8uK#h6*q6imfAP|99kpO0KpR;J~m8Ik2;Y-P%p$U|7>*Xi+@Qn(eWotr&ARe=K@_Ob&;7oId~jg|T&%}eAFtSp;rpRC4`Kz&~yJF`4mj30LCyIYHs<v4})N7<>Jwb4@8u<63o@yQBU@iDirm#nwZioq%1=o{`pFJ0d-7H9A$2rJ+0gB-u!S)M$zOVk~uxHN@$k27wpFjPL_*y-97a`OZ_@VYfy%0@c>qjL90bH81Ca{5F8Xg`T^t~Xb1|Lx@$e*TAcXz$V(M8Z>8Q!go*nNpm}1zXJkrw;7i&n4Y;Zf$zDo!6OE-|Cb8d~eQl1hB=^>~#7*mcVRjW@YM>3GVf6<|x{9t&>Pr%B4Cu<ulv{CtmyKBSF!Xj|FAm`a2A}b8f=>tJuQrH=mx&7C`Fn`uf0z?Q=W-=KOBCV8%m23iduL_epe}t{CsuZ(T0t(vG|&$Aji@emk)7oR2BWF+Q-O;=H*s@k_AU^UN1ID-$2sQE-TO2uXgAn{E2T_X>sTA1*dEz<z-R&~U^#&E4=tui$|PNM;gL8pt%Ctxa*r0Ul~=Ye{E~f`h;0@q?h4-=RRj$2ljFgZ$z~b5e*xbbjB9TV&x_$!P6*f7zJL8bI=8zNtbTwrO0%fKP0+%EyD@SPhggfhvSksBOoRT6r0K^A+q%FPY(>Txxy<2HJ&g`~&DP$fef%b#QAq=!d;h54|+SrV9py<Bz;(3PduR4HFUwBE8Cxnyf7Wq}KwT0EB7t<M+?48PmHy`m_R~9b!p`BFj@BeF_VQ`Q?r>IU)38c=F~3;4*O=C}@%`YO{<#+Y#l{kT;GnVWHlpr6Bn46uTA9o&C4^*%NTi>+U{q`^hqeFnFU0x_QIPZmYBWV4!@I-Sp^@qsd4l2+lk0_w>Ph`slRbs6~6U@Qy^{{EEAth(wZgz?t#%A<k5i;aC=^;!S>k{J2qC&cTk^UI}zQ3vKfPs0zF`(bL~Un&aJ%MCRCr8l?I<*JaX&H>|nbs>!_pN>&f)&@m!y+v3GiMm3hSw%r)$4Zy5LaZ1P_)~y~KztAi9lE&0ZYjk<LXWuXLgXC5gh~8t{X|D0p`&IL&_qg}q&M)>2`iLpH@>Df8Hk7|JHL<BqtZr1`>H({R<V%760BMlFs($?Lx#iXA!n!!-ChGj!&dHD8{WN_hI7n{mm-<Ol$?d{#Hbhlt+BR0t+s)MtTeDPChEs0uk$T9*`uTCr=a=1E+@#^3g2WYRmLrXl6pq2JudwA}IvB5IBF*Knu~7R7?Eb1(@{)@|HCHiOZ97azSK2#R8uYtTBW~Fq7RVSp;`*I<<=dD(RT~*3Ut_mbO-*r>yYO|;#`KatNbVLTku=@IBM;8|herxOhO|FOM*Mw{^OgCf86#xYrG^ojso63BwzGCF&~DU9nb2-~klf?L+ncJKF@q3vc}L6X;X$&)8-UfQ`e8w@noF`cUo4eVgXCUp2-XEx-i#=L)3XlE>9L>)$KK}+K$=LZ%1<5=8g@t)(`^6!KFLQe3iE}$9#_hpa?_@}%d;6!(N2ayY3_G<eJmD^0Ln2y2qQvMg-Bb|GV=|v09DIc8X%*Lw5rs1u~VpeOotl~kbVG*|2kaPh%|d{knDo00Jl+Nfso*g@iwR~!dwP;wi0qGA?P8JXFA*sVF9tH6U}foO%Y{#V`3`eGNXz-pWnmRRj=$Njik2WnDIy?-0$fTgo17kl0E(X;533Ihl1|W_jYt9rVdX%IkkLodA+<^wjLQ9BfE8UoCgB|KW&O6Ea(ccWc{#ct5tb8QK%~*+}Hg9KWWkuFJ((wDI0HP;;k$N`|b@$0dUJkZP9NYK9&&jfWM`%=#N*a00%!L1tdVN)=KHcP<&2r&9BJu-BlyK7(wiZ{eeCJ8^_}lZ_P}6pot&M-2Sup#Bqc@(#K%+TdGStf3~g^KbgsF*CR4O_HEM4`pvr;P1WiYS3*{k&I8RyWu)oYW}{jwmeLtnaUzj;oK4Gh*zg#>CTKd$$s+Matqf;=LmUukGa0|KSXzw3@;9XbkaD0^J|2qA9CJiVF=wmwbT$;F;GT~&9v#_*U5*(N^6|R^)g{dtBu@-T1Egsyr(`9QDV1uqPUDwWWocq%M}63Md#e1Q<pIMz$t1Bl)vVv1XsW-@opBB}<##~uX)-)Wo{}YyMA2uez<PatMT8<5G9xC=3zV2}!u~6^L6d-a?6{bM9|vIHk_Y||=!Y8>DmcU%Bu@t<Jfm0+B^pL1(x7sDrdAHcoAr7MqV3z*F*H@^gCY}WppAC+{RT{7Sf_x*Gn~BB!VEKF%B1_Ff||d>j&(Z4MUT1f$B_X&(-Xh75E_mbZ4toV1u$*evxSP^+Iw0VnGrrw@(=(}i(KGz&u)<hXmg`ekB-((N8`ovJ98K1Q~3=`Ipu2QBXRLKnas0n@>~FU*k~2ABig(rr=l)X$yfaGT0INrJP$4g=d|8R96S>(SW2qPp#m&?kGq&Nn>~2O3W<3$y6<nAkvf>~1=fQ2MWN~(Ol^kWi+Fn>MBbn|h^;X<X8&eM@{lXJ@<2CTl_yu^Y<+fx=9-|um-^&B(lA4=d{`Wzq2}V`GWL!UBMTmOkiDN$)lVI|bH32ja+prO&oIQi1)gPVi><}x%4~V29-$d9*UMdu_Z^L1!5H_*kkl1b)8bCN`vC`?z>KvHjfZxQD#e1WWgS&+p<Z5LBrFA8_XFA`u-jN_Q6TXHx8x=lXN**b^{=xa?hoCAy_7E<57&-|jm0LM@}p}`NzujHCz@P!)RN6kdDV?Pb-FF^;ta;#YXiQ1$gHO{&;#_KOSP5BdbqVPyR1=w9^wsqwhhWzXf94I&s0E&!>qAX6+^}3s+OlJRZv_E-4gfKBTPTbv*m^zkqZ{sVUoe3<(aNb"
BLOB += "i?d}*bLmOUbw_y5s8#C5JS53@682AFqqDB<TB=OcI&+J4EeDIQivc%n#v4WpGlKcYCJ=oCGw^zArClE7EY6l~8}=S$-6>s}cz0cu3(%bkusALIpvm1>X}(+kuyW8zSHx4$<i>{KoH+9@>KG=pxW$IkqM+g#Uw|Dl{mwdTl_eovG~;m4o4k*oK5@2Kt$qf)gXU-5gP`0XYIdQS4uO8da73c_#$IAhEp*?8!GAz(j%}@C{yrX=LQ_nE9+H01Puj`bou~9**L_d0caPJK4wG$L`rLg`)5~z9W6*6k_PhIGf#R1t{1CQ6y*PeB+#-^-c)Mwo;o=%A9J@h^CM<o3+=?meqI;V^KQK=XTKI`DqT1BjPF^Bsx@UYbFccuGy{S80x@J_O?e+36v=40=atOV3V`w$^a_1i_iCq4<8}c{7?k^2&9UvEopa@D~v5}cc-%?!3ujMse8Y5$5I<?c>d2-jn&CA0^aQ1EGjQAFkxNYm;R#F#>I?bi$)_2waX<0rl*eWeiYlhBe&PNXaQ*ADjJr~_wrH)8-#UV-_@NVxN=q2^(C1WJDDe;#*!y>uhmO{Y@#+YT9re(ncG^UdKh9UA528YX5JRFHcL)}jVDp1VSQ$ysdeFJ@@F1ZTO3feT=bPg5r<jQA=+<_(GqCkd8-c3dza`mz9gn{qGmoxTEtKvThv#<5BCSlV?xZy7L%6X=>GDPn74thvkaHaD3vDnD)u;1+#gkv~^eIs%}CQVtNGvRh_%$LPQITDIT%yy&Ng6c6uwqujkbZaV$5^RAohBZX)VHsa3*%PZ#0i!-9eZf&%l$t|iM_)fyicBYaKu^eW!4Y6M1{d;l30&b`e?MT7d{D?I#Jv4iZ~<=Nn<OD0fuA9AA8MxQ$}}AH^l*Myun*_skpB|0V3;N_bbnwlK<Y$~GK7%Jk?px=X))SpWtQ+k)f2F5XJ5aMe1_+a>BDe04NC$$1~>&C!t4yCP!C1gMp=zf(NqdFWH$|k)jWR2D0bsb1k5$-nZ#_Z5}Ik!j4kAu$oV1i0Ba$@-*wb_qiMj}F0mih5?9v>Zv}@)M8W_daZv}Mp}bxBrn&~(E%(WAy~f{!2oNFHI0FEq3_IpBT^4~aR5tb_UfH1fxA@7LR*tsoi<5c?<djpopXB|}V7m0E3;M|+vS;g!H$t~SQz5u)3=fk7ndUJ4NjdWP%)d`8-V<s37vr5w;@7ihZlwh!0hlr3%8!YZh!_J8_7BLk?#c^!K^NiMYX;yuY$=vvk0eGC+md5ZOS7~g@^#or>eP%{(M0zfS54K5CZktAASXD=-u}UUh{ubvqexMA!kxGQzQl%ag0N?I)U8OeBf#E=1_uV=R7=jxS4}Gtg|VhvRx~PZKFFCg<i)m0(Mukd854FQZXGa-dir1FlZvV8bNTkM=0Uww$fQ+=+C$_K37R9=XEm#tx1yf*-<_8&RqxE7m*0sJ3;JN4LbUE17#x5Q>WDO5Eai>-4*h1+Zvmf4qA2xwqtFBn63M7c!9YXg(JhQuwNwO76>(lS6CrsXQn^aSf_}|X(Q>E?KJ%D&zzYb93=+T%AliL!C>-_;-&PN;Yw3cSP{eEhi-$y11#J1|z(7CJQ)D?UmV}zCNjfPlubPS_pAsv`pK009C#WFH<6Pnt2nS6PxjK~Rqke0uTA`?yCvF;mROz@ZTP~VWD5q*#ca(X1CD4rT{G(nr=G8^N9pB#2OX+zj6dHBxeUKKO92fva*@_~{g|uF@4mcz9ox`g;)`zKIdrK*b)njHpZbobg*nVno5Y!}ELit$LG@}VQD;W7XU9m*R)k@8o3a->ZQ*jx6Vu<YLMl};wyU}RYj8Zw1jYi{|4iN!fnU_;gEI`C>4c_#Beegr}4r<paL<I))(_E955|y**Qn6NTm~C?o?$wAQmb;clO#(aLmRJ_~9WA9p{={~xWJ0yl)n98rO^&s}gBBuM756>E1Hx&o7|X`#5`4w{=fAS4fRlfxpBpkMMSA`>Uw_me4T4Q!=XVD%9I4`n*<<N^Q7>3yiIM1t{Eqk=!6ptmCXrKO%7wA}?9jkXwC-q8%ie8TI~wNRY9n2%iKWwW_7f%df%4**noVgcNhFCCcbTTEphJZiBF`~(IBHT>(xL%wMTwe%V|BrDIj)>5Qz$kHZ7XSOu=#noX8=o4YqvFN78~>D#Z}Ri!MkJ<A`ucNCQO0#?=c6|+BHLYC$YC7r;;vH&O^JN{#Ep5YoeHQD0tEftiZUTL!Y;2&%3Wnhc8OK5_=SB*3n?|n0TW|R%4B7p^zfiZ9Tw_QPWGa#;I97sTvMkB|3FF2aLQVZ3&Py%cYB{5Q)1Ckt%iq*up#NOx4INM&k|o7FL3T?1HKkojGH%T~ER7!V*twHCq9(zb|c($OTBoc^RZMg#wlB1l%Sw(TLTAArwh8Xp@3-z07N7aRpj0FvoSLjQgNSuPN-cK}I&ASPFUmUjh@vL|_0)k=mgSg{#?I6$(~Za1<LVMQnC{C4$GlA`MDp%|=cXl5n-sR5_KvRxBIc96FeFe;^J*lZFM#m5V0$Rd)_T{)e6+k*;BOChluebu=1@U<>yn)Yb)C=pJv1m25ImZHk{LrdFUpEHT&V&^j>kDt3VvHm)N*hc<m}YhWu}v|0uQ*5Wguoopy!HH}g>8fiD!whb)VppQfRjX{$d_3lNS4Mr)K!}N4G5MZSl3V5TQv9%gitWIe$GF!kr5kn7a(i$xxff>N!Lpht!s>pu|6YHdeI#oVsmC7M*DzF$3D$BNF3SiBo0F;jK%OTx>%h5UBK^!wR^y4W8QOh$%bYc}R#7~`RXLez8^tyMzL(L%eO6_jbG++3GqbWf34JOz|r**AeaL7;<$Q{L3FrPV{T6Q>5Jg<ytf{E{g@^Bpn<moMeL4Z!xGoy`KD6zNx$y`UQ?}6K};;P|oI8DaD0CD_f%4ZubL-{~+SrA)-rBt)QIkf&vVBlH;+cW|EFyYcAVPrS%jR2W9nPghMo!$9s>lC{XzuQ#nz}~E92;CH1f_>s9zG>ngMIIsv_swpyI>~<faqUlRh|DoeE1uxHgNhvFPf(%3"
BLOB += "yORB0nY2{5wyN0&Y!LQJ1fRe^Z)ib}#ag1FZCfOd1kG+6T>na}4{f_~t7j{|S_eyI+3yvvenRAqfh~Ah$ivNG1e$0+aT9^y-|?ibU2vtYAdK8Num#eUP1>d+&+B$nEa{1)Sjs07_+JvIQMsst-U)?d2q@eA(Da%@+R~0;U|;*Al$;Q`2U9y12y4b3v-e;@gR14yg}j)O+=`<*8hlAKM0Utq@x_FxHR?6_*HF_i+7w+iA@q2WBT1Jf>T24S^FaCD{;hB_2oi&@36&7OZqsiD&G1D$6>^3Ht*5#94Uzk#n;-*|5n6;?rJD3t#6!kh5W^lgnDqm2K6s5u1sw?7KQJ^v{wE~2B(b_*=+8*hR2`*~DPc`)Lrsn*6%~50QVHgouH-{xr?gcfCjaXthjvI_Bw@(5Bm&vvy4C|LM3_;55^)L-VV#_9X>llbmf#S2j8=_C!?uzMHOfkHt)^2(WfZT1pjp|GvxsR_JLU$|BsHpJ<#M@3bq%z_83*x9D2e;=#=3>T_+WVSKBt7g7~;0?-k`W^xjr{A4-`H(=)4eh2liV8`EvvQDwy1|IWX_s&4=*jz+Udgx`W0Bli#m(b#nkNT>0*x;2^*NTnMS|AR`xIcOcz?@g(s<215WB%5_5!Bm*wO*9~#dfrD3oD+6!=Cm>Hc8(c5|Gn+#m2e=*Jv73X)1|0`rMrMPl@Ilp?W;7e|9LV`D<|b^|PacYnMoCHK3=-x)XaH(4WkBG{IKm>10*HpA3|fFIJHb6FoQra>>y!zoCIh3@RJJw6!0?P<0&F1I1=|sf=0q@TV_;ZAFs`Xxf*hRhf>R6(c0(|pf?zm>ftCMA@SoHE9BbEeenl{|D;Sp>)WpD7)RJOg)E<I0lYw!WDV1xAbm@o=9%K=XIReBTcPz?WfLm-od3eX@4sJnei`=vt`{P3NB-vr-YIzh^<T}@w)<w>~jbcLs%WS8k?2vvKrzu1Mhh$b{C@zi?L=;It6c<-loM}mBD&=kpSqo8=6v`oR<vL8K8lo`XQ55EDl%a^+6za7oQHCP^ITgaG1cek@FBM~qNlX?OH&>j=B6FkYOqK+fCB<an#!WI5g`q%oK@@Ig6?_78V*`7-0yz;s7E>|>oj<x~bPv<H2}0PLBZRpQ7O-3xL)ulx|H~V>oPR$4Wy-T@50Pg*{quI)PaX@6hPXXJ&I0DZuK9#++;&g<i<q*EL9I;*_mjuBk8bDEu~KAVoU!DgveL@RSGTaT&|v{axcXS+5w1=al7y%K|9=r;3?b~|6_@7)o(foAP9XwZIxxlQJQJ|oXE6kuAvg>{<JpoSXbb^LE2dRbp^iW;mSvqQIpN6%9(Vw?j5UC=jzj}jVkz4cS<226rhA=pZgHj~ARw;t!tX*Wq7VRNsa61=<v^VSZ4QK00Oo)U0P8>ofTOq?Ba#ZM08GOw0ClJr01T@@27n^00x$)u2vi_l0T9R_5Xl5tn`0voRuKq-=rNXEZ3Mz<8haCsHV_DmA`paL03fWk5GZ4n!WIX3kqF}(fFfmGjf(?`%7G#W5)Q<E27w|6k}go;K!F2UJw@vS5IZsma`X=<E~r`=jRdP;P4o_p>s02idLi@gCr|B(sN^)^G@0k{zEZVR?qNFXdt8__Qv7^&gu^KF@@?_vhc#CCj4sn1d8Dys03FoDTf!9UVOc-HN9M00)vu0uHp<tJCL4vTqjF_T{XZJ7r}H`bpXX1Pua|?%byZH@Ajw@lFuhpZplo!yI{dsY&F&s{2EP;tcqX>xK#S!7%~EWh1-SiKxUjo`&YGjAM|bVy%@NOiESe~7G2_v^>hOjc&hB=B-L4Ng)Oe4^!r$3Uu;`V{qC9+Ax@B#Xz#BgVD7<#C#>-*wZuhHjRRDmsW7t9Ru376+<h?WwfXF*`HUQ#g$7C{R<;q}L+=Z#0#R*e4AadcD5&==+z2)^XBDKx_7b#MPsPOKTb)uBDN!{ib9$no+gQ=$5ykDyv{Tk&6o62#9F%N2V0TLzv9Q^H?%u*)gT>e)!8h?cV*Wdl*nfpiY>vpoVdzmfrL8jO_!VMaZ)l8ZKTC|9{+U3Y7l3=OWyNf#O&6Rm(!zk}+tteBt&UhB*nax5nlO@bsU7Z_fo>@(j7$_KKpx9=a=~f<L^QM`<T7mvzK;28T!a=lKIC%_T2@t%qKl{`JPtX$d50I#BfwjKyzr}7BP|NUNo1&dDLaLPV5=ODlVl-@_8y7B%`-0ADt;tA>d6~NjYtB*iDH383^uh>hN;HSxJW|Zvbao4-EY(vUVj{bf;^7j5;Ng+(lMbkxWOWAN_hpg!VoKy455+$%W>;u<itt-BzhnSe2@Ya+uGA<ff!$chBq$)o$kwPSVca=TV)1XWfvgB*<EVTq1e#}c$_gvA!1H%Zq3INotwQf9F|F6&k``pfD1o$bW~xQ7lg^$_y68rp-M?clZYPSNOS^UxnLPo*dOalObl-spEdAuW#^$|IHvtiT8P~e`k{7FPDKmNP+kEq)nVYX-;N~gN%@;L1<+`woVyG^Mm0Bc=d7QtPK{rZa>V1C4=soB}7_D8up)A#8S?=Mj5tJD466P;NWu_N(CX>ZF@DLM&o1L{i_?8Ua3_1c76LXmj?F?dyDW(l>wg_*#n7Ul7r_jU9WUOgmb^%PT_Tx-Povyx_nw+ZvqIBEOZp)ePDw*&%G*@0oQTu8$+6_V8rSd@Rwy)}c2ny#yVJz`}USQX={{{ZXiSz"

W = 1024
H = 1024
MX = 26
RIGHT = W - MX
INK = (17, 17, 17)
PAPER = (255, 255, 255)
GOLD = (185, 151, 91)
BEIGE = (233, 223, 201)
LAND_EDGE = (168, 156, 122)
GRID = (216, 216, 216)
SOFT = (150, 150, 150)


def _load_glyphs():
    """Decode the blob into {(size, codepoint): (w, h, adv, bx, by, bits)}.

    Record header is 8 bytes: size(B) code(H) w(B) h(B) adv(B) bx(b)
    by(b), then ceil(w*h/8) packed bits, row-major, MSB first.
    """
    raw = zlib.decompress(base64.b85decode(BLOB.encode("ascii")))
    glyphs = {}
    i = 0
    n = len(raw)
    while i + 8 <= n:
        size, code, w, h, adv, bx, by = struct.unpack_from(">BHBBBbb",
                                                           raw, i)
        i += 8
        nbytes = (w * h + 7) // 8
        glyphs[(size, code)] = (w, h, adv, bx, by, raw[i:i + nbytes])
        i += nbytes
    return glyphs


GLYPHS = _load_glyphs()

# The blob above was baked from PlayfairDisplay-Bold.ttf, which ships
# beside this file for provenance. The blob is self-contained, so the
# program needs no font access at run time and runs from any working
# directory; the path is resolved relative to this file, not the cwd.
FONT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "PlayfairDisplay-Bold.ttf")


def text_width(text, size):
    w = 0
    for ch in text:
        g = GLYPHS.get((size, ord(ch)))
        w += g[2] if g else size // 2
    return w


class Page:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.buf = bytearray(bytes(bg) * (w * h))

    def set_px(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i] = color[0]
            self.buf[i + 1] = color[1]
            self.buf[i + 2] = color[2]

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.buf[i:i + len(row)] = row

    def hline(self, x0, x1, y, color):
        if x1 < x0:
            x0, x1 = x1, x0
        self.fill_rect(x0, y, x1 - x0 + 1, 1, color)

    def vline(self, x, y0, y1, color):
        if y1 < y0:
            y0, y1 = y1, y0
        self.fill_rect(x, y0, 1, y1 - y0 + 1, color)

    def rect(self, x, y, w, h, color):
        self.fill_rect(x, y, w, 1, color)
        self.fill_rect(x, y + h - 1, w, 1, color)
        self.fill_rect(x, y, 1, h, color)
        self.fill_rect(x + w - 1, y, 1, h, color)

    def line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set_px(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def polyline(self, pts, color):
        for i in range(len(pts)):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % len(pts)]
            self.line(x0, y0, x1, y1, color)

    def fill_poly(self, pts, color):
        ys = [p[1] for p in pts]
        ymin, ymax = min(ys), max(ys)
        n = len(pts)
        for y in range(ymin, ymax + 1):
            xs = []
            for i in range(n):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % n]
                if (y1 <= y < y2) or (y2 <= y < y1):
                    t = (y - y1) / (y2 - y1)
                    xs.append(x1 + t * (x2 - x1))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.hline(int(xs[k]), int(xs[k + 1]), y, color)

    def fill_circle(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = int((r * r - dy * dy) ** 0.5)
            self.hline(cx - dx, cx + dx, cy + dy, color)

    def diamond(self, cx, cy, r, color):
        self.fill_poly([(cx, cy - r), (cx + r, cy),
                        (cx, cy + r), (cx - r, cy)], color)

    def text(self, s, x, baseline, size, color, align="left", xscale=1.0):
        """Draw text; x is the left edge (or centre/right per align)."""
        w = int(text_width(s, size) * xscale)
        if align == "center":
            x -= w // 2
        elif align == "right":
            x -= w
        cur = float(x)
        for ch in s:
            g = GLYPHS.get((size, ord(ch)))
            if g is None:
                cur += size // 2 * xscale
                continue
            gw, gh, adv, bx, by, bits = g
            for py in range(gh):
                for px in range(gw):
                    bit = (bits[(py * gw + px) // 8] >>
                           (7 - (py * gw + px) % 8)) & 1
                    if bit:
                        ox = int(cur + (bx + px) * xscale)
                        self.set_px(ox, baseline + by + py, color)
            cur += adv * xscale

    def wrap(self, s, size, max_w):
        lines = []
        cur = ""
        for word in s.split(" "):
            trial = word if not cur else cur + " " + word
            if text_width(trial, size) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


def write_png(page, path):
    raw = bytearray()
    for y in range(page.h):
        raw.append(0)
        raw += page.buf[y * page.w * 3:(y + 1) * page.w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        out = struct.pack(">I", len(data)) + typ + data
        return out + struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)

    ihdr = struct.pack(">IIBBBBB", page.w, page.h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
           chunk(b"IDAT", comp) + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def out_path():
    cands = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        cands.append(env)
    cands.append("/output")
    cands.append(".")
    for cand in cands:
        try:
            os.makedirs(cand, exist_ok=True)
            p = os.path.join(cand, "entry.png")
            with open(p, "wb") as f:
                f.write(b"")
            return p
        except OSError:
            continue
    return "entry.png"

# ---------------------------------------------------------------- data
# Highlights: (num, place, region, headline, deck, lat, lon, nudge)
HIGHLIGHTS = [
    (1, "KYIV", "EUROPE",
     "Russian strikes kill at least 12 across Ukraine",
     "Missiles hit Kyiv; the Kaniv dam on the Dnipro is shut to traffic. "
     "Kyiv lacks Patriot missiles.",
     50.45, 30.52, (0, 0)),
    (2, "REKO DIQ", "ASIA",
     "Pakistan mine siege ends: 8 hostages dead",
     "Troops killed all 7 gunmen; the 8 dead hostages include 3 foreigners. "
     "A big foreign mine is shut.",
     30.2, 67.0, (0, 0)),
    (3, "FORT HOOD", "AMERICAS",
     "Firing squad executes Fort Hood gunman",
     "Nidal Hasan killed 13 people at the Texas base in 2009. The Army's "
     "first execution since 1961.",
     31.13, -97.77, (0, 0)),
    (4, "GAZA", "MIDDLE EAST",
     "Storms flood Gaza tent camps",
     "WHO: 570 meningitis cases since October.",
     31.5, 34.47, (-8, -8)),
    (5, "KORDOFAN", "AFRICA",
     "Drone strikes kill 35 civilians",
     "Wedding guests among the dead in Kordofan.",
     13.0, 30.0, (0, 0)),
    (6, "RIYADH", "MIDDLE EAST",
     "Saudi downs Houthi missile",
     "It was aimed at Riyadh; a drone was also downed.",
     24.71, 46.68, (-2, 14)),
    (7, "HORMUZ", "MIDDLE EAST",
     "Iran says 5 tankers exploded",
     "No ship named; unconfirmed.",
     26.0, 52.0, (10, -12)),
    (8, "BANJUL", "AFRICA",
     "Gambia votes with marbles",
     "Barrow seeks a third term vs six rivals.",
     13.45, -16.58, (0, 0)),
    (9, "CARACAS", "AMERICAS",
     "Stones thrown at Machado's convoy",
     "Venezuela's opposition leader was unhurt.",
     10.48, -66.88, (0, 0)),
    (10, "SPACE", "ASIA",
     "Tianwen-2 collects asteroid samples",
     "Probe touched Kamo'oalewa, 03:59 UTC.",
     39.9, 116.4, (0, 0)),
    (11, "KASSANDA", "AFRICA",
     "Bus and taxi collide, killing 10",
     "Six more badly hurt in Kassanda district.",
     0.55, 31.8, (0, 0)),
    (12, "LONDON", "EUROPE",
     "Chelsea beat Liverpool 3-0",
     "Liverpool had a man sent off at Stamford Bridge.",
     51.48, -0.19, (0, 0)),
    (13, "ABU DHABI", "MIDDLE EAST",
     "Hadjar takes first F1 pole",
     "Red Bull's Hadjar starts the Abu Dhabi final first.",
     24.47, 54.37, (-8, -14)),
]

# Also on: (num, headline, region, lat, lon, nudge)
ALSO = [
    (14, "Diesel strike in 6th day", "AMERICAS", -16.5, -68.15, (0, 0)),
    (15, "Zaporizhzhia strike kills 4", "EUROPE", 47.85, 35.12, (11, -6)),
    (16, "Tanker hit, 3 hurt", "MIDDLE EAST", 25.0, 57.0, (16, 9)),
    (17, "Claims 92 drones downed", "EUROPE", 50.45, 30.52, (-11, -9)),
    (18, "Hezbollah vows protests", "MIDDLE EAST", 33.89, 35.5, (10, -8)),
    (19, "Guterres: Gaza 'punishment'", "MIDDLE EAST", 40.75, -73.97,
     (-22, 1)),
    (20, "Ties Gaza exit to disarming", "MIDDLE EAST", 31.5, 34.47,
     (-12, 12)),
    (21, "AI labs find crypto weak spots", "GLOBAL", 37.77, -122.42, (0, 0)),
    (22, "SpiceJet grounds flights", "ASIA", 28.6, 77.2, (0, 0)),
    (23, "Pope's concert for the poor", "EUROPE", 41.9, 12.45, (0, 0)),
    (24, "Bitcoin at 2024 low", "GLOBAL", 40.71, -74.0, (-13, -16)),
    (25, "Court denies Hasan's last stay", "AMERICAS", 31.13, -97.77,
     (11, 10)),
    (26, "Mangione: 'certainly not a hero'", "AMERICAS", 40.71, -74.0,
     (2, -18)),
    (27, "Thousands march for slain cop", "AMERICAS", 39.75, -74.22, (8, 16)),
    (28, "Monks rally against ICJ", "ASIA", 13.76, 100.5, (0, 0)),
    (29, "HIV tests for Fiji travellers", "OCEANIA", -18.14, 178.44, (-5, 0)),
    (30, "Kunar landslide kills 3", "ASIA", 34.8, 71.1, (11, -8)),
    (31, "'Human zoo' victims laid to rest", "AMERICAS", 5.48, -53.2, (0, 0)),
    (32, "Fujian tunnel fire", "ASIA", 26.08, 119.3, (0, 0)),
    (33, "US probes F-16 downing as friendly fire", "AMERICAS", 38.9, -77.04,
     (-7, 14)),
    (34, "Ghana, S. Africa near World Cup", "AFRICA", 5.6, -0.19, (0, 0)),
    (35, "Hegseth seeks huge Pentagon boost", "AMERICAS", 38.87, -77.05,
     (21, -11)),
    (36, "Bolsonaro leaves hospital", "AMERICAS", -23.55, -46.63, (0, 0)),
    (37, "Iran, Saudi ministers meet in Doha", "MIDDLE EAST", 25.29, 51.53,
     (-16, 0)),
    (38, "China water-cannons Philippine ship", "ASIA", 15.13, 117.75, (0, 0)),
    (39, "Georgia 34-17 Texas in SEC final", "AMERICAS", 33.76, -84.4,
     (-20, -12)),
    (40, "Nigeria Plateau raids, 50+ toll", "AFRICA", 9.93, 8.89, (0, 0)),
]

STATS = [
    ("12", "DEAD IN UKRAINE STRIKES"),
    ("35", "KILLED IN KORDOFAN"),
    ("50+", "DEAD IN NIGERIA RAIDS"),
    ("92", "DRONES DOWNED"),
    ("570", "MENINGITIS CASES IN GAZA"),
]

UTC_STRIP = [
    ("03:59 UTC", "Tianwen-2 samples asteroid"),
    ("08:00 UTC", "Gambia votes with marbles"),
    ("14:00 UTC", "Hadjar takes first F1 pole"),
    ("07:00 WIB", "The UTC day ends at 07:00 WIB"),
]

# Schematic continents, as (lon, lat) points, drawn by hand.
NORTH_AMERICA = [
    (-168, 66), (-158, 58), (-145, 60), (-130, 54), (-124, 40), (-117, 33),
    (-108, 24), (-97, 16), (-88, 14), (-82, 9), (-79, 8), (-83, 15),
    (-88, 21), (-92, 19), (-97, 26), (-90, 30), (-82, 28), (-80, 32),
    (-75, 38), (-70, 42), (-66, 45), (-59, 48), (-55, 52), (-62, 56),
    (-68, 58), (-76, 62), (-86, 66), (-95, 69), (-115, 69), (-135, 69),
    (-155, 71), (-165, 68),
]
GREENLAND = [
    (-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
    (-20, 74), (-25, 78), (-35, 80), (-50, 80), (-58, 76), (-60, 70),
]
SOUTH_AMERICA = [
    (-80, 9), (-75, 10), (-72, 12), (-64, 10), (-60, 8), (-54, 6),
    (-52, 4), (-50, 0), (-44, -3), (-38, -5), (-35, -8), (-39, -15),
    (-41, -23), (-48, -28), (-52, -33), (-58, -38), (-62, -41), (-66, -45),
    (-68, -50), (-68, -54), (-72, -54), (-74, -48), (-73, -40), (-72, -30),
    (-70, -20), (-73, -15), (-77, -12), (-81, -6), (-81, 0), (-80, 6),
]
AFRICA = [
    (-18, 15), (-16, 20), (-14, 25), (-10, 30), (-6, 33), (0, 36), (10, 37),
    (12, 34), (20, 32), (30, 31), (33, 28), (35, 23), (37, 18), (40, 15),
    (43, 12), (48, 11), (51, 12), (48, 5), (42, 0), (40, -5), (40, -12),
    (36, -18), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27),
    (12, -18), (13, -12), (12, -6), (9, -1), (9, 4), (4, 6), (-8, 5),
    (-13, 8), (-17, 12),
]
EURASIA = [
    (-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (2, 51),
    (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
    (13, 66), (18, 69), (25, 71), (30, 70), (35, 68), (40, 68), (45, 68),
    (55, 69), (65, 69), (75, 72), (85, 73), (95, 74), (105, 76), (115, 73),
    (125, 72), (135, 71), (145, 72), (155, 70), (160, 69), (170, 67),
    (178, 65), (178, 62), (170, 60), (162, 58), (158, 52), (155, 50),
    (150, 45), (142, 45), (140, 40), (138, 35), (135, 33), (130, 33),
    (127, 35), (126, 38), (122, 39), (120, 35), (122, 30), (120, 25),
    (118, 22), (114, 22), (110, 20), (108, 18), (105, 10), (103, 8),
    (100, 7), (98, 10), (96, 15), (94, 17), (92, 21), (90, 22), (88, 22),
    (86, 20), (83, 18), (80, 15), (80, 10), (77, 8), (76, 10), (74, 14),
    (72, 20), (70, 22), (68, 23), (66, 25), (64, 25), (61, 25), (59, 23),
    (55, 17), (48, 14), (43, 12), (41, 16), (39, 21), (37, 25), (35, 29),
    (36, 36), (34, 36), (31, 36), (28, 37), (26, 38), (24, 39), (22, 38),
    (20, 40), (18, 40), (15, 40), (12, 42), (8, 44), (3, 43), (0, 40),
    (-2, 37), (-6, 36), (-9, 37),
]
AUSTRALIA = [
    (114, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
    (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (147, -39),
    (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
    (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
    (122, -17), (118, -20),
]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
      (-3, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 35), (141, 39),
         (141, 41), (143, 42), (141, 45), (140, 44), (139, 41), (137, 37),
         (135, 34), (132, 33)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24),
              (45, -25), (43, -22), (43, -18)]
NEW_ZEALAND = [(167, -45), (170, -42), (174, -41), (176, -38), (178, -37),
               (175, -36), (172, -35), (169, -38), (167, -42)]
BORNEO = [(109, 1), (111, 3), (114, 4), (117, 6), (119, 1), (117, -3),
          (114, -4), (110, -3), (109, 0)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -6),
           (100, -2), (97, 2)]
NEW_GUINEA = [(131, -1), (135, -3), (138, -5), (141, -7), (145, -7),
              (148, -9), (150, -10), (147, -9), (143, -8), (140, -8),
              (136, -4), (132, -2)]

CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA,
              AUSTRALIA, UK, JAPAN, MADAGASCAR, NEW_ZEALAND, BORNEO,
              SUMATRA, NEW_GUINEA]

ONE_LINER = ("Missiles over Kyiv, a siege ended in Balochistan, a firing "
             "squad in Texas \u2014 and a first pole for Hadjar in Abu Dhabi.")

DATE_CHECK = ("News to 10:53 UTC, 6 Dec 2026 \u2014 the 5 December UTC day "
              "is complete; this paper covers Saturday 5 December 2026 "
              "in full.")

# ---------------------------------------------------------------- layout

def draw_kicker(p, x, baseline, size, num, place, region):
    n = str(num)
    p.text(n, x, baseline, size, GOLD)
    p.text(" \u2014 " + place + " \u00b7 " + region,
           x + text_width(n, size), baseline, size, INK)


def draw_card(p, x, w, kick_base, num, place, region, headline, deck,
              kick_size, head_size, head_lh, max_head_lines):
    draw_kicker(p, x, kick_base, kick_size, num, place, region)
    lines = p.wrap(headline, head_size, w)[:max_head_lines]
    base = kick_base + head_size + 6
    for i, ln in enumerate(lines):
        p.text(ln, x, base + i * head_lh, head_size, INK)
    deck_base = base + (len(lines) - 1) * head_lh + 20
    dlines = p.wrap(deck, 12, w)[:2]
    for i, ln in enumerate(dlines):
        p.text(ln, x, deck_base + i * 15, 12, INK)


def build():
    p = Page(W, H, PAPER)

    # Top line.
    p.text("40 STORIES FROM ONE DAY", MX, 20, 10, INK)
    p.text("SATURDAY 5 DECEMBER 2026 \u00b7 FINAL EDITION", RIGHT, 20, 10,
           INK, align="right")
    p.fill_rect(MX, 26, RIGHT - MX, 2, INK)

    # Masthead, squeezed horizontally only if it would overflow.
    mast = "THE WORLD IN ONE DAY"
    mw = text_width(mast, 80)
    xs = min(1.0, (RIGHT - MX) / mw)
    p.text(mast, W // 2, 122, 80, INK, align="center", xscale=xs)

    # Dateline with drawn diamonds.
    date_txt = "SATURDAY 5 DECEMBER 2026"
    dw = text_width(date_txt, 14)
    p.text(date_txt, W // 2, 140, 14, INK, align="center")
    p.diamond(W // 2 - dw // 2 - 20, 134, 5, GOLD)
    p.diamond(W // 2 + dw // 2 + 20, 134, 5, GOLD)
    p.fill_rect(MX, 148, RIGHT - MX, 3, INK)
    p.fill_rect(MX, 152, RIGHT - MX, 1, INK)

    # The day in UTC strip.
    sy, sh = 158, 26
    p.rect(MX, sy, RIGHT - MX, sh, INK)
    p.fill_rect(MX, sy, 124, sh, INK)
    p.text("THE DAY IN UTC", MX + 62, sy + 17, 12, PAPER, align="center")
    cell_w = (RIGHT - MX - 124) // 4
    for i, (t, label) in enumerate(UTC_STRIP):
        cx = MX + 124 + i * cell_w
        if i:
            p.vline(cx, sy, sy + sh - 1, INK)
        p.text(t, cx + cell_w // 2, sy + 10, 12, INK, align="center")
        p.text(label, cx + cell_w // 2, sy + 23, 10, INK, align="center")

    # Stat boxes.
    by, bh = 190, 36
    bw = (RIGHT - MX - 4 * 5) // 5
    for i, (num, label) in enumerate(STATS):
        bx = MX + i * (bw + 5)
        p.rect(bx, by, bw, bh, INK)
        p.text(num, bx + bw // 2, by + 24, 30, INK, align="center")
        p.text(label, bx + bw // 2, by + 34, 10, INK, align="center")

    # Region bar: counts verified against the 40 stories.
    bar1 = ("ASIA 7 \u00b7 AMERICAS 11 \u00b7 EUROPE 5 \u00b7 MIDDLE EAST 9 "
            "\u00b7 AFRICA 5 \u00b7 OCEANIA 1 \u00b7 GLOBAL 2 \u2014 ")
    bar2 = "40 STORIES"
    bw_total = text_width(bar1, 14) + text_width(bar2, 14)
    bx = (W - bw_total) // 2
    p.text(bar1, bx, 244, 14, INK)
    p.text(bar2, bx + text_width(bar1, 14), 244, 14, GOLD)
    p.fill_rect(MX, 252, RIGHT - MX, 3, INK)
    p.fill_rect(MX, 256, RIGHT - MX, 1, INK)

    # Highlight row 1: three wide cards.
    row1_x = [MX, 354, 682]
    for (num, place, region, head, deck, _la, _lo, _n), x in zip(
            HIGHLIGHTS[:3], row1_x):
        draw_card(p, x, 316, 276, num, place, region, head, deck,
                  12, 23, 26, 2)
    for gx in (342, 670):
        p.vline(gx, 264, 368, SOFT)
    p.hline(MX, RIGHT, 372, SOFT)

    # Highlight rows 2 and 3: five narrow cards each.
    row5_x = [MX, 222, 418, 614, 810]
    for row, kick_base in ((HIGHLIGHTS[3:8], 392),
                           (HIGHLIGHTS[8:13], 498)):
        for (num, place, region, head, deck, _la, _lo, _n), x in zip(
                row, row5_x):
            draw_card(p, x, 186, kick_base, num, place, region, head, deck,
                      10, 18, 21, 2)
        for gx in (212, 408, 604, 800):
            p.vline(gx, kick_base - 12, kick_base + 80, SOFT)
    p.hline(MX, RIGHT, 478, SOFT)
    p.hline(MX, RIGHT, 584, SOFT)

    # Map section header.
    p.text("WHERE IT HAPPENED \u2014 PINS 1\u201313 GOLD \u00b7 14\u201340 BLACK",
           MX, 600, 12, INK)
    p.text("ALSO ON SATURDAY 5 DECEMBER 2026 \u2014 27 MORE", RIGHT, 600, 12,
           INK, align="right")

    # Map: equirectangular, lat +84..-58.
    map_x, map_y, map_w, map_h = MX, 608, 620, 244
    lat_top, lat_bot = 84.0, -58.0

    def proj(lat, lon):
        x = map_x + (lon + 180.0) / 360.0 * map_w
        y = map_y + (lat_top - lat) / (lat_top - lat_bot) * map_h
        return int(round(x)), int(round(y))

    for lon in range(-150, 151, 30):
        gx, _ = proj(0, lon)
        p.vline(gx, map_y, map_y + map_h, GRID)
    for lat in (60, 30, 0, -30, -60):
        _, gy = proj(lat, 0)
        p.hline(map_x, map_x + map_w, gy, GRID)
    for cont in CONTINENTS:
        pts = [proj(lat, lon) for lon, lat in cont]
        p.fill_poly(pts, BEIGE)
        p.polyline(pts, LAND_EDGE)
    p.rect(map_x, map_y, map_w, map_h, INK)

    # Pins: gold for highlights 1-13, black for 14-40.
    stories = ([(n, la, lo, nd) for n, _pl, _rg, _h, _d, la, lo, nd
                in HIGHLIGHTS] +
               [(n, la, lo, nd) for n, _h, _rg, la, lo, nd in ALSO])
    for num, lat, lon, (dx, dy) in stories:
        cx, cy = proj(lat, lon)
        cx += dx
        cy += dy
        gold_pin = num <= 13
        p.fill_circle(cx, cy, 7 if gold_pin else 6,
                      GOLD if gold_pin else INK)
        label = str(num)
        lw = text_width(label, 10)
        p.text(label, cx - lw // 2, cy + 4, 10, PAPER)

    # Also-on list, one line per story.
    lx = 658
    for i, (num, head, region, _la, _lo, _n) in enumerate(ALSO):
        line = "%d \u00b7 %s \u2014 %s" % (num, head, region)
        lw = text_width(line, 12)
        xs = min(1.0, (RIGHT - lx) / lw)
        p.text(line, lx, 620 + i * 12, 12, INK, xscale=xs)

    # The day in one line.
    p.rect(MX, 938, RIGHT - MX, 38, INK)
    p.fill_rect(MX, 938, 4, 38, GOLD)
    p.text("THE DAY IN", 40, 954, 12, GOLD)
    p.text("ONE LINE", 40, 968, 12, GOLD)
    olines = p.wrap(ONE_LINER, 12, 838)
    if len(olines) == 1:
        p.text(olines[0], 150, 962, 12, INK)
    else:
        for i, ln in enumerate(olines[:2]):
            p.text(ln, 150, 954 + i * 14, 12, INK)

    # Date check.
    p.rect(MX, 980, RIGHT - MX, 28, INK)
    p.fill_rect(MX, 980, 4, 28, GOLD)
    p.text("DATE CHECK", 40, 1000, 12, GOLD)
    p.text(DATE_CHECK, 150, 1000, 12, INK)

    # Footer.
    p.text("THE WORLD IN ONE DAY \u00b7 SATURDAY 5 DECEMBER 2026 \u00b7 "
           "40 STORIES \u00b7 NEWS TO 10:53 UTC, 6 DEC 2026 \u00b7 SOURCES: "
           "AP \u00b7 BBC \u00b7 AFP \u00b7 REUTERS \u00b7 AL JAZEERA \u00b7 "
           "MAKE.FUN", W // 2, 1020, 10, INK, align="center")
    return p


def main():
    page = build()
    path = out_path()
    size = write_png(page, path)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
