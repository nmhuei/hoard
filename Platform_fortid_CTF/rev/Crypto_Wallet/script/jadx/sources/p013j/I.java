package p013j;

import p011i.C;

/* JADX INFO: loaded from: classes.dex */
public final class I extends AbstractViewOnTouchListenerC0154v0 {

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final /* synthetic */ N f2627j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final /* synthetic */ Q f2628k;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public I(Q q2, Q q3, N n2) {
        super(q3);
        this.f2628k = q2;
        this.f2627j = n2;
    }

    @Override // p013j.AbstractViewOnTouchListenerC0154v0
    public final C b() {
        return this.f2627j;
    }

    @Override // p013j.AbstractViewOnTouchListenerC0154v0
    public final boolean c() {
        Q q2 = this.f2628k;
        if (q2.getInternalPopup().b()) {
            return true;
        }
        q2.f.f(q2.getTextDirection(), q2.getTextAlignment());
        return true;
    }
}
