CREATE TABLE senior_citizens (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(255),
    last_name VARCHAR(255),
    suffix VARCHAR(50),
    middle_name VARCHAR(255),
    address VARCHAR(255),senior_citizenssenior_citizenssenior_citizens
    sss VARCHAR(50),
    gsis VARCHAR(50),
    social_pension VARCHAR(50),
    id_no VARCHAR(50),
    indigent ENUM('Yes', 'No'),
    birthday DATE,
    status ENUM('LIVING', 'DECEASED', 'TRANSFERRED')
);
