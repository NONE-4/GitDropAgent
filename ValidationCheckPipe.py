import {
  Body,
  Controller,
  Get,
  Module,
  Param,
  ParseIntPipe,
  Post,
  Query,
  ValidationPipe,
} from '@nestjs/common';
import { NestFactory } from '@nestjs/core';
import { Type } from 'class-transformer';
import {
  IsArray,
  IsEmail,
  IsInt,
  IsNotEmpty,
  IsOptional,
  IsString,
  Max,
  Min,
  MinLength,
  ValidateNested,
} from 'class-validator';

// ==========================================
// 1. DTO 정의 (유효성 검사 규칙)
// ==========================================
class AddressDto {
  @IsString()
  @IsNotEmpty({ message: '도시는 필수 입력값입니다.' })
  city: string;

  @IsString()
  @IsNotEmpty({ message: '우편번호는 필수 입력값입니다.' })
  zipCode: string;
}

class CreateUserDto {
  @IsString({ message: '이름은 문자열이어야 합니다.' })
  @IsNotEmpty({ message: '이름은 필수 입력값입니다.' })
  @MinLength(2, { message: '이름은 최소 2글자 이상이어야 합니다.' })
  username: string;

  @IsEmail({}, { message: '올바른 이메일 형식이 아닙니다.' })
  email: string;

  @IsInt({ message: '나이는 정수여야 합니다.' })
  @Min(0, { message: '나이는 0 이상이어야 합니다.' })
  @Max(150, { message: '나이는 150 이하여야 합니다.' })
  age: number;

  @IsOptional()
  @IsArray()
  @IsString({ each: true, message: '태그는 문자열 배열이어야 합니다.' })
  tags?: string[];

  // 중첩 객체 검증
  @IsOptional()
  @ValidateNested()
  @Type(() => AddressDto)
  address?: AddressDto;
}

class GetUsersQueryDto {
  @IsOptional()
  @Type(() => Number) // Query 파라미터는 기본적으로 string이므로 number로 변환
  @IsInt()
  @Min(1)
  page?: number = 1;
}

// ==========================================
// 2. Controller 정의 (Pipe 적용)
// ==========================================
@Controller('users')
class UsersController {
  // Body 검증
  @Post()
  createUser(@Body() createUserDto: CreateUserDto) {
    return {
      status: 'success',
      message: '사용자 생성 검증 통과',
      data: createUserDto,
    };
  }

  // Param(내장 ParseIntPipe) & Query(DTO ValidationPipe) 검증
  @Get(':id')
  getUser(
    @Param('id', ParseIntPipe) id: number,
    @Query() query: GetUsersQueryDto,
  ) {
    return {
      status: 'success',
      userId: id,
      page: query.page,
    };
  }
}

// ==========================================
// 3. Module 정의
// ==========================================
@Module({
  controllers: [UsersController],
})
class AppModule {}

// ==========================================
// 4. Bootstrap (전역 ValidationPipe 설정 및 서버 실행)
// ==========================================
async function bootstrap() {
  const app = await NestFactory.create(AppModule);

  app.useGlobalPipes(
    new ValidationPipe({
      whitelist: true, // DTO에 없는 속성 자동 제거
      forbidNonWhitelisted: true, // DTO에 없는 속성이 포함되면 400 Bad Request 발생
      transform: true, // 페이로드 데이터를 DTO 클래스 인스턴스 및 지정된 타입으로 자동 변환
    }),
  );

  await app.listen(3000);
  console.log('Server is running on http://localhost:3000');
}
bootstrap();
