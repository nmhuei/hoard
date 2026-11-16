package com.fortid.cryptowallet;

/* JADX INFO: loaded from: classes.dex */
public final class GeoPoint {
    private final double latitude;
    private final double longitude;

    public GeoPoint(double d2, double d3) {
        this.latitude = d2;
        this.longitude = d3;
    }

    public static /* synthetic */ GeoPoint copy$default(GeoPoint geoPoint, double d2, double d3, int i2, Object obj) {
        if ((i2 & 1) != 0) {
            d2 = geoPoint.latitude;
        }
        if ((i2 & 2) != 0) {
            d3 = geoPoint.longitude;
        }
        return geoPoint.copy(d2, d3);
    }

    public final double component1() {
        return this.latitude;
    }

    public final double component2() {
        return this.longitude;
    }

    public final GeoPoint copy(double d2, double d3) {
        return new GeoPoint(d2, d3);
    }

    public boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof GeoPoint)) {
            return false;
        }
        GeoPoint geoPoint = (GeoPoint) obj;
        return Double.compare(this.latitude, geoPoint.latitude) == 0 && Double.compare(this.longitude, geoPoint.longitude) == 0;
    }

    public final double getLatitude() {
        return this.latitude;
    }

    public final double getLongitude() {
        return this.longitude;
    }

    public int hashCode() {
        return Double.hashCode(this.longitude) + (Double.hashCode(this.latitude) * 31);
    }

    public String toString() {
        return "GeoPoint(latitude=" + this.latitude + ", longitude=" + this.longitude + ")";
    }
}
