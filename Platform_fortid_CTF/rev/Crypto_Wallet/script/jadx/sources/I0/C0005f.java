package I0;

import com.google.android.material.internal.CheckableImageButton;

/* JADX INFO: renamed from: I0.f, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0005f extends t {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ int f305e;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public /* synthetic */ C0005f(s sVar, int i2) {
        super(sVar);
        this.f305e = i2;
    }

    @Override // I0.t
    public void r() {
        switch (this.f305e) {
            case 0:
                s sVar = this.b;
                sVar.f343o = null;
                CheckableImageButton checkableImageButton = sVar.g;
                checkableImageButton.setOnLongClickListener(null);
                A.a.r0(checkableImageButton, null);
                break;
        }
    }
}
