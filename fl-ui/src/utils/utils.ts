export const StringToBoolean = (stringValue: string): boolean => {
    switch (stringValue) {
        case 'true':
            return true;
        case 'false':
            return false;
        default:
            throw new Error(`Invalid string value: ${stringValue}`);
    }
};