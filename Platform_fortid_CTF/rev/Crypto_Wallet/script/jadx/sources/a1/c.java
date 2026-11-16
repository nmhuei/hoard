package a1;

import B.i;
import f1.e;
import f1.j;
import f1.k;
import f1.u;
import f1.v;
import java.math.BigInteger;
import java.util.Hashtable;

/* JADX INFO: loaded from: classes.dex */
public abstract class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final Hashtable f891a;
    public static final Hashtable b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final Hashtable f892c;

    static {
        a aVar = new a(10);
        a aVar2 = new a(21);
        a aVar3 = new a(26);
        a aVar4 = new a(27);
        a aVar5 = new a(28);
        a aVar6 = new a(29);
        b bVar = new b(0);
        b bVar2 = new b(1);
        b bVar3 = new b(2);
        a aVar7 = new a(0);
        a aVar8 = new a(1);
        a aVar9 = new a(2);
        a aVar10 = new a(3);
        a aVar11 = new a(4);
        a aVar12 = new a(5);
        a aVar13 = new a(6);
        a aVar14 = new a(7);
        a aVar15 = new a(8);
        a aVar16 = new a(9);
        a aVar17 = new a(11);
        a aVar18 = new a(12);
        a aVar19 = new a(13);
        a aVar20 = new a(14);
        a aVar21 = new a(15);
        a aVar22 = new a(16);
        a aVar23 = new a(17);
        a aVar24 = new a(18);
        a aVar25 = new a(19);
        a aVar26 = new a(20);
        a aVar27 = new a(22);
        a aVar28 = new a(23);
        a aVar29 = new a(24);
        a aVar30 = new a(25);
        f891a = new Hashtable();
        b = new Hashtable();
        f892c = new Hashtable();
        d("secp112r1", d.f, aVar);
        d("secp112r2", d.g, aVar2);
        d("secp128r1", d.f915t, aVar3);
        d("secp128r2", d.f916u, aVar4);
        d("secp160k1", d.f904i, aVar5);
        d("secp160r1", d.f903h, aVar6);
        d("secp160r2", d.f917v, bVar);
        d("secp192k1", d.f918w, bVar2);
        d("secp192r1", d.F, bVar3);
        d("secp224k1", d.f919x, aVar7);
        d("secp224r1", d.f920y, aVar8);
        d("secp256k1", d.f905j, aVar9);
        d("secp256r1", d.f898G, aVar10);
        d("secp384r1", d.f921z, aVar11);
        d("secp521r1", d.f893A, aVar12);
        d("sect113r1", d.f901d, aVar13);
        d("sect113r2", d.f902e, aVar14);
        d("sect131r1", d.f909n, aVar15);
        d("sect131r2", d.f910o, aVar16);
        d("sect163k1", d.f899a, aVar17);
        d("sect163r1", d.b, aVar18);
        d("sect163r2", d.f906k, aVar19);
        d("sect193r1", d.f911p, aVar20);
        d("sect193r2", d.f912q, aVar21);
        d("sect233k1", d.f913r, aVar22);
        d("sect233r1", d.f914s, aVar23);
        d("sect239k1", d.f900c, aVar24);
        d("sect283k1", d.f907l, aVar25);
        d("sect283r1", d.f908m, aVar26);
        d("sect409k1", d.f894B, aVar27);
        d("sect409r1", d.f895C, aVar28);
        d("sect571k1", d.f896D, aVar29);
        d("sect571r1", d.f897E, aVar30);
    }

    public static BigInteger a(String str) {
        return new BigInteger(1, k1.b.a(str));
    }

    public static b1.a b(e eVar, String str) {
        b1.a aVar = new b1.a(eVar, k1.b.a(str));
        k kVarB = aVar.b();
        e eVar2 = kVarB.f2347a;
        if (eVar2 != null) {
            BigInteger bigInteger = eVar2.f2335d;
            eVar2.m(kVarB, "bc_wnaf", new u(Math.min(16, v.h(bigInteger == null ? eVar2.i() + 1 : bigInteger.bitLength(), 16, v.g) + 3)));
        }
        return aVar;
    }

    public static e c(f1.d dVar, i iVar) {
        int i2;
        v vVar;
        synchronized (dVar) {
            i2 = dVar.f;
            vVar = dVar.f2337h;
        }
        i iVar2 = new i(dVar, iVar);
        if (i2 != 0 && i2 != 1 && i2 != 2 && i2 != 4) {
            throw new IllegalStateException("unsupported coordinate system");
        }
        v vVar2 = dVar.b;
        v vVar3 = dVar.f2334c;
        BigInteger bigInteger = dVar.f2335d;
        BigInteger bigInteger2 = dVar.f2336e;
        BigInteger bigInteger3 = dVar.f2330i;
        f1.d dVar2 = new f1.d(bigInteger3);
        dVar2.f2330i = bigInteger3;
        dVar2.f2331j = dVar.f2331j;
        dVar2.f2332k = new j(dVar2, null, null);
        dVar2.b = vVar2;
        dVar2.f2334c = vVar3;
        dVar2.f2335d = bigInteger;
        dVar2.f2336e = bigInteger2;
        dVar2.f = 4;
        if (dVar2 == dVar) {
            throw new IllegalStateException("implementation returned current curve");
        }
        synchronized (dVar2) {
            dVar2.f = i2;
            dVar2.g = iVar2;
            dVar2.f2337h = vVar;
        }
        return dVar2;
    }

    public static void d(String str, Z0.d dVar, b1.c cVar) {
        f891a.put(str, dVar);
        f892c.put(dVar, str);
        b.put(dVar, cVar);
    }
}
