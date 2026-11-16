package Z;

import java.util.Comparator;

/* JADX INFO: renamed from: Z.n, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0047n implements Comparator {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f822a;

    public /* synthetic */ C0047n(int i2) {
        this.f822a = i2;
    }

    /* JADX WARN: Code restructure failed: missing block: B:24:0x004e, code lost:
    
        if (r3 == null) goto L33;
     */
    /* JADX WARN: Code restructure failed: missing block: B:29:0x0059, code lost:
    
        if (r3 != false) goto L26;
     */
    /* JADX WARN: Code restructure failed: missing block: B:40:?, code lost:
    
        return -1;
     */
    @Override // java.util.Comparator
    /*
        Code decompiled incorrectly, please refer to instructions dump.
        To view partially-correct add '--show-bad-code' argument
    */
    public final int compare(java.lang.Object r7, java.lang.Object r8) {
        /*
            r6 = this;
            r0 = 0
            r1 = 1
            r2 = -1
            int r3 = r6.f822a
            switch(r3) {
                case 0: goto L3a;
                case 1: goto L30;
                case 2: goto L16;
                default: goto L8;
            }
        L8:
            android.view.View r7 = (android.view.View) r7
            android.view.View r8 = (android.view.View) r8
            int r7 = r7.getTop()
            int r8 = r8.getTop()
            int r7 = r7 - r8
            return r7
        L16:
            android.view.View r7 = (android.view.View) r7
            android.view.View r8 = (android.view.View) r8
            java.util.WeakHashMap r3 = K.J.f401a
            float r7 = K.B.g(r7)
            float r8 = K.B.g(r8)
            int r3 = (r7 > r8 ? 1 : (r7 == r8 ? 0 : -1))
            if (r3 <= 0) goto L2a
            r0 = r2
            goto L2f
        L2a:
            int r7 = (r7 > r8 ? 1 : (r7 == r8 ? 0 : -1))
            if (r7 >= 0) goto L2f
            r0 = r1
        L2f:
            return r0
        L30:
            s.i r7 = (p030s.i) r7
            s.i r8 = (p030s.i) r8
            int r7 = r7.b
            int r8 = r8.b
            int r7 = r7 - r8
            return r7
        L3a:
            Z.p r7 = (Z.C0049p) r7
            Z.p r8 = (Z.C0049p) r8
            androidx.recyclerview.widget.RecyclerView r3 = r7.f828d
            if (r3 != 0) goto L44
            r4 = r1
            goto L45
        L44:
            r4 = r0
        L45:
            androidx.recyclerview.widget.RecyclerView r5 = r8.f828d
            if (r5 != 0) goto L4b
            r5 = r1
            goto L4c
        L4b:
            r5 = r0
        L4c:
            if (r4 == r5) goto L53
            if (r3 != 0) goto L51
            goto L63
        L51:
            r0 = r2
            goto L6d
        L53:
            boolean r3 = r7.f826a
            boolean r4 = r8.f826a
            if (r3 == r4) goto L5c
            if (r3 == 0) goto L63
            goto L51
        L5c:
            int r1 = r8.b
            int r2 = r7.b
            int r1 = r1 - r2
            if (r1 == 0) goto L65
        L63:
            r0 = r1
            goto L6d
        L65:
            int r7 = r7.f827c
            int r8 = r8.f827c
            int r7 = r7 - r8
            if (r7 == 0) goto L6d
            r0 = r7
        L6d:
            return r0
        */
        throw new UnsupportedOperationException("Method not decompiled: Z.C0047n.compare(java.lang.Object, java.lang.Object):int");
    }
}
