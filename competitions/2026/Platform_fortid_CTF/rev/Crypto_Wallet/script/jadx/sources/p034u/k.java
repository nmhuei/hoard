package p034u;

import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public m f3226a;
    public ArrayList b;

    public static long a(f fVar, long j2) {
        m mVar = fVar.f3217d;
        if (mVar instanceof i) {
            return j2;
        }
        ArrayList arrayList = fVar.f3222k;
        int size = arrayList.size();
        long jMin = j2;
        for (int i2 = 0; i2 < size; i2++) {
            d dVar = (d) arrayList.get(i2);
            if (dVar instanceof f) {
                f fVar2 = (f) dVar;
                if (fVar2.f3217d != mVar) {
                    jMin = Math.min(jMin, a(fVar2, ((long) fVar2.f) + j2));
                }
            }
        }
        if (fVar != mVar.f3234i) {
            return jMin;
        }
        long j3 = mVar.j();
        f fVar3 = mVar.f3233h;
        long j4 = j2 - j3;
        return Math.min(Math.min(jMin, a(fVar3, j4)), j4 - ((long) fVar3.f));
    }

    public static long b(f fVar, long j2) {
        m mVar = fVar.f3217d;
        if (mVar instanceof i) {
            return j2;
        }
        ArrayList arrayList = fVar.f3222k;
        int size = arrayList.size();
        long jMax = j2;
        for (int i2 = 0; i2 < size; i2++) {
            d dVar = (d) arrayList.get(i2);
            if (dVar instanceof f) {
                f fVar2 = (f) dVar;
                if (fVar2.f3217d != mVar) {
                    jMax = Math.max(jMax, b(fVar2, ((long) fVar2.f) + j2));
                }
            }
        }
        if (fVar != mVar.f3233h) {
            return jMax;
        }
        long j3 = mVar.j();
        f fVar3 = mVar.f3234i;
        long j4 = j2 + j3;
        return Math.max(Math.max(jMax, b(fVar3, j4)), j4 - ((long) fVar3.f));
    }
}
