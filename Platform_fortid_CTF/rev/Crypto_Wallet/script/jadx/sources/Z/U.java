package Z;

import android.os.Parcel;
import android.os.Parcelable;

/* JADX INFO: loaded from: classes.dex */
public final class U extends O.b {
    public static final Parcelable.Creator<U> CREATOR = new G0.d(3);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public Parcelable f683i;

    public U(Parcel parcel, ClassLoader classLoader) {
        super(parcel, classLoader);
        this.f683i = parcel.readParcelable(classLoader == null ? L.class.getClassLoader() : classLoader);
    }

    @Override // O.b, android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        super.writeToParcel(parcel, i2);
        parcel.writeParcelable(this.f683i, 0);
    }
}
