package Z0;

import M0.q;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class i extends e implements Iterable {
    public final c[] g;

    public i(a aVar) {
        c[] cVarArr;
        int i2 = aVar.b;
        if (i2 == 0) {
            cVarArr = a.f875d;
        } else {
            c[] cVarArr2 = aVar.f876a;
            if (cVarArr2.length == i2) {
                aVar.f877c = true;
                cVarArr = cVarArr2;
            } else {
                cVarArr = new c[i2];
                System.arraycopy(cVarArr2, 0, cVarArr, 0, i2);
            }
        }
        this.g = cVarArr;
    }

    @Override // Z0.e
    public final boolean b(e eVar) {
        if (!(eVar instanceof i)) {
            return false;
        }
        i iVar = (i) eVar;
        c[] cVarArr = this.g;
        int length = cVarArr.length;
        if (iVar.g.length != length) {
            return false;
        }
        for (int i2 = 0; i2 < length; i2++) {
            e eVarA = cVarArr[i2].a();
            e eVarA2 = iVar.g[i2].a();
            if (eVarA != eVarA2 && !eVarA.b(eVarA2)) {
                return false;
            }
        }
        return true;
    }

    @Override // Z0.e, Z0.c
    public final int hashCode() {
        c[] cVarArr = this.g;
        int length = cVarArr.length;
        int iHashCode = length + 1;
        while (true) {
            length--;
            if (length < 0) {
                return iHashCode;
            }
            iHashCode = (iHashCode * 257) ^ cVarArr[length].a().hashCode();
        }
    }

    @Override // java.lang.Iterable
    public final Iterator iterator() {
        return new q(this.g);
    }

    public final String toString() {
        c[] cVarArr = this.g;
        int length = cVarArr.length;
        if (length == 0) {
            return "[]";
        }
        StringBuffer stringBuffer = new StringBuffer("[");
        int i2 = 0;
        while (true) {
            stringBuffer.append(cVarArr[i2]);
            i2++;
            if (i2 >= length) {
                stringBuffer.append(']');
                return stringBuffer.toString();
            }
            stringBuffer.append(", ");
        }
    }
}
