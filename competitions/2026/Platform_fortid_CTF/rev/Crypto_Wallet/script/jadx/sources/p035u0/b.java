package p035u0;

import A.a;
import android.graphics.Typeface;
import com.google.android.material.chip.Chip;
import p044z0.h;
import p044z0.i;

/* JADX INFO: loaded from: classes.dex */
public final class b extends a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ int f3237e;
    public final /* synthetic */ Object f;

    public /* synthetic */ b(int i2, Object obj) {
        this.f3237e = i2;
        this.f = obj;
    }

    private final void A0(int i2) {
    }

    @Override // A.a
    public final void f0(int i2) {
        switch (this.f3237e) {
            case 0:
                break;
            default:
                i iVar = (i) this.f;
                iVar.f3575d = true;
                h hVar = (h) iVar.f3576e.get();
                if (hVar != null) {
                    f fVar = (f) hVar;
                    fVar.y();
                    fVar.invalidateSelf();
                }
                break;
        }
    }

    @Override // A.a
    public final void g0(Typeface typeface, boolean z2) {
        switch (this.f3237e) {
            case 0:
                Chip chip = (Chip) this.f;
                f fVar = chip.f1740e;
                chip.setText(fVar.f3246C0 ? fVar.f3249E : chip.getText());
                chip.requestLayout();
                chip.invalidate();
                break;
            default:
                if (!z2) {
                    i iVar = (i) this.f;
                    iVar.f3575d = true;
                    h hVar = (h) iVar.f3576e.get();
                    if (hVar != null) {
                        f fVar2 = (f) hVar;
                        fVar2.y();
                        fVar2.invalidateSelf();
                    }
                    break;
                }
                break;
        }
    }
}
