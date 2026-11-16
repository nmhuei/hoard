package I;

import com.google.android.material.bottomsheet.BottomSheetBehavior;

/* JADX INFO: loaded from: classes.dex */
public final class f {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final boolean f275a;
    public final Object b;

    public f(e eVar, boolean z2) {
        this.b = eVar;
        this.f275a = z2;
    }

    public boolean a() {
        return this.f275a;
    }

    /* JADX WARN: Code duplicated, block: B:21:0x0036  */
    public boolean b(CharSequence charSequence, int i2) {
        if (charSequence == null || i2 < 0 || charSequence.length() - i2 < 0) {
            throw new IllegalArgumentException();
        }
        if (((e) this.b) == null) {
            return a();
        }
        char c2 = 0;
        c2 = 2;
        for (int i3 = 0; i3 < i2 && c2 == 2; i3++) {
            byte directionality = Character.getDirectionality(charSequence.charAt(i3));
            f fVar = g.f276a;
            if (directionality == 0) {
                c2 = 1;
                continue;
            } else if (directionality != 1 && directionality != 2) {
                switch (directionality) {
                    case 14:
                    case 15:
                        c2 = 1;
                        continue;
                    case 16:
                    case 17:
                        break;
                    default:
                        c2 = 2;
                        continue;
                }
            }
        }
        if (c2 == 0) {
            return true;
        }
        if (c2 != 1) {
            return a();
        }
        return false;
    }

    public f(BottomSheetBehavior bottomSheetBehavior, boolean z2) {
        this.b = bottomSheetBehavior;
        this.f275a = z2;
    }
}
