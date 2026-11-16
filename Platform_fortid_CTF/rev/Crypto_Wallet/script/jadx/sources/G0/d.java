package G0;

import I0.I;
import Z.U;
import android.os.Parcel;
import android.os.Parcelable;
import p013j.b1;

/* JADX INFO: loaded from: classes.dex */
public final class d implements Parcelable.ClassLoaderCreator {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f179a;

    public /* synthetic */ d(int i2) {
        this.f179a = i2;
    }

    @Override // android.os.Parcelable.ClassLoaderCreator
    public final Object createFromParcel(Parcel parcel, ClassLoader classLoader) {
        switch (this.f179a) {
            case 0:
                return new e(parcel, classLoader);
            case 1:
                return new I(parcel, classLoader);
            case 2:
                if (parcel.readParcelable(classLoader) == null) {
                    return O.b.f537h;
                }
                throw new IllegalStateException("superState must be null");
            case 3:
                return new U(parcel, classLoader);
            case 4:
                return new b1(parcel, classLoader);
            case 5:
                return new p026p0.a(parcel, classLoader);
            case 6:
                return new p028q0.b(parcel, classLoader);
            case 7:
                return new p039x.f(parcel, classLoader);
            default:
                return new p044z0.a(parcel, classLoader);
        }
    }

    @Override // android.os.Parcelable.Creator
    public final Object[] newArray(int i2) {
        switch (this.f179a) {
            case 0:
                return new e[i2];
            case 1:
                return new I[i2];
            case 2:
                return new O.b[i2];
            case 3:
                return new U[i2];
            case 4:
                return new b1[i2];
            case 5:
                return new p026p0.a[i2];
            case 6:
                return new p028q0.b[i2];
            case 7:
                return new p039x.f[i2];
            default:
                return new p044z0.a[i2];
        }
    }

    @Override // android.os.Parcelable.Creator
    public final Object createFromParcel(Parcel parcel) {
        switch (this.f179a) {
            case 0:
                return new e(parcel, (ClassLoader) null);
            case 1:
                return new I(parcel, null);
            case 2:
                if (parcel.readParcelable(null) == null) {
                    return O.b.f537h;
                }
                throw new IllegalStateException("superState must be null");
            case 3:
                return new U(parcel, null);
            case 4:
                return new b1(parcel, null);
            case 5:
                return new p026p0.a(parcel, (ClassLoader) null);
            case 6:
                return new p028q0.b(parcel, null);
            case 7:
                return new p039x.f(parcel, null);
            default:
                return new p044z0.a(parcel, null);
        }
    }
}
