package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class w implements n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ i f2371a;
    public final /* synthetic */ byte b;

    public w(i iVar, byte b) {
        this.f2371a = iVar;
        this.b = b;
    }

    @Override // f1.n
    public final o a(o oVar) {
        if (oVar instanceof x) {
            return oVar;
        }
        x xVar = new x();
        xVar.f2372a = null;
        BigInteger bigInteger = q.f2356a;
        i iVar = this.f2371a;
        i iVar2 = (i) iVar.k();
        byte[][] bArr = this.b == 0 ? q.f2358d : q.f;
        int length = (bArr.length + 1) >>> 1;
        i[] iVarArr = new i[length];
        iVarArr[0] = iVar;
        int length2 = bArr.length;
        int i2 = 3;
        while (true) {
            e eVar = iVar.f2347a;
            if (i2 >= length2) {
                eVar.getClass();
                eVar.l(iVarArr, 0, length, null);
                xVar.f2372a = iVarArr;
                return xVar;
            }
            int i3 = i2 >>> 1;
            byte[] bArr2 = bArr[i2];
            i iVarV = (i) eVar.j();
            int i4 = 0;
            for (int length3 = bArr2.length - 1; length3 >= 0; length3--) {
                i4++;
                byte b = bArr2[length3];
                if (b != 0) {
                    iVarV = (i) iVarV.v(i4).a(b > 0 ? iVar : iVar2);
                    i4 = 0;
                }
            }
            if (i4 > 0) {
                iVarV = iVarV.v(i4);
            }
            iVarArr[i3] = iVarV;
            i2 += 2;
        }
    }
}
